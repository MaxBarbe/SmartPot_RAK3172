param([double]$FeedX=52.95,[double]$TipTrim=0,[int]$Across=3,[switch]$MeshOnly,[string]$Label='reference_868', [string]$ReferenceProject=(Join-Path $PSScriptRoot 'modeles\Antenne_feuille_reference.cst'))
$ErrorActionPreference='Stop'
if($FeedX -lt 52.15 -or $FeedX -gt 54.8 -or $TipTrim -lt -8 -or $TipTrim -gt 12){throw 'Geometry parameter outside safe design bounds'}
if($Label -notmatch '^[A-Za-z0-9_]+$'){throw 'Invalid label'}
$root=$PSScriptRoot
$out=Join-Path $root "essais\$Label"
if(Test-Path -LiteralPath $out){throw 'Trial already exists'}
New-Item -ItemType Directory -Path $out -Force | Out-Null
$app=New-Object -ComObject CSTStudio.Application
$m=$app.OpenFile([IO.Path]::GetFullPath($ReferenceProject))
if($null -eq $m){$m=$app.Active3D()}
$app.SetQuietMode($true)
$result=[ordered]@{label=$Label;feed_x_mm=$FeedX;tip_trim_mm=$TipTrim;frequency_GHz=.868;port_type='face_1mm_physical_edges';metal_model='opaque_lossy_sheet';solver='HF Time Domain';cells_across_strip=$Across;solver_return=$null;status='running';S11_real=$null;S11_imag=$null;S11_dB=$null}
function State {$result | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $out 'etat.json') -Encoding utf8}
try{
 $m.SaveAs((Join-Path $out "$Label.cst"),$true)
 $m.StoreParameter('feed_x',$FeedX)
 $m.StoreParameter('tip_trim',$TipTrim)
 if(!$m.Rebuild()){throw 'Geometry rebuild failed'}
 if(($m.Solid()).GetNumberOfShapes() -ne 2){throw 'Expected one substrate and one connected copper sheet'}
 $td=@'
ChangeSolverType "HF Time Domain"
With Mesh
.MeshType "PBA"
.MergeThinPECLayerFixpoints "True"
.ConsiderSpaceForLowerMeshLimit "False"
End With
With MeshSettings
.SetMeshType "Hex"
.Set "Version", 1
.Set "StepsPerWaveNear", "10"
.Set "StepsPerWaveFar", "4"
.Set "StepsPerBoxNear", "20"
.Set "StepsPerBoxFar", "4"
.Set "UseRatioLimitGeometry", "0"
.Set "UseSameMinStepGeometryXYZ", "0"
.Set "MinStepGeometryX", "0.05"
.Set "MinStepGeometryY", "0.05"
.Set "MinStepGeometryZ", "0.05"
.Set "WavelengthRefinementSameAsNear", "0"
.Set "GeometryRefinementSameAsNear", "0"
End With
With Solver
.SteadyStateLimit "-70"
.SteadyStateDurationType "Number of pulses"
.NumberOfPulseWidths "200"
.MaximumNumberOfThreads "4"
.FrequencySamples "3001"
End With
'@
 if(!$m.AddToHistory('Controlled spatial mesh and temporal solver',$td)){throw 'CST rejected TD settings'}
 # Requested fixpoints: actual native mesh resolution must be independently audited.
 $xIntervals=@(@(50.499999,51.546391),@(($FeedX-0.5),($FeedX+0.5)),@(55.482817,56.579037),@(78.403779,79.499999))
 $yIntervals=@(@(-51.5,-50.5),@(-58.05,-57),@(-54.55,-53.5))
 foreach($interval in $xIntervals){for($i=1;$i -lt $Across;$i++){($m.Mesh()).AddAutomeshFixpoint($true,$false,$false,($interval[0]+($interval[1]-$interval[0])*$i/$Across),-58,0)}}
 foreach($interval in $yIntervals){for($i=1;$i -lt $Across;$i++){($m.Mesh()).AddAutomeshFixpoint($false,$true,$false,60,($interval[0]+($interval[1]-$interval[0])*$i/$Across),0)}}
 for($i=1;$i -lt $Across;$i++){($m.Mesh()).AddAutomeshFixpoint($false,$false,$true,60,-58,(-.8+.8*$i/$Across))}
 ($m.Mesh()).Update()
 $result.mesh_cells=($m.Mesh()).GetNumberOfMeshCells()
 State
 if($result.mesh_cells -gt 100000){throw 'Mesh exceeds native Learning Edition allowance; solver not started'}
 $m.Save()
 State
 if($MeshOnly){$result.status='mesh_checked_not_solved';$m.Save();return}; $result.solver_return=($m.Solver()).Start()
 $m.Save()
 if($result.solver_return -eq 0){throw 'CST solve failed; inspect native Model.log'}
 if(!$m.SelectTreeItem('1D Results\S-Parameters\S1,1')){throw 'Native S11 missing'}
 foreach($view in @('real','imaginary','magnitudedb')){
   ($m.Plot1D()).PlotView($view)
   ($m.Plot1D()).Plot()
   $ex=$m.ASCIIExport();$ex.Reset();$ex.FileName((Join-Path $out "S11_$view.txt"));$ex.Execute()
 }
 $result.status='solve_complete_numerical_validation_pending'

 $m.Save()
 Copy-Item -LiteralPath (Join-Path $out ($Label+'\Result\Model.log')) -Destination (Join-Path $out 'journal_CST.log')
}catch{$result.status='failed';$result.error=$_.Exception.Message;throw}
finally{State; $log=Join-Path $out ($Label+'\Result\Model.log');if(Test-Path -LiteralPath $log){Copy-Item -LiteralPath $log -Destination (Join-Path $out 'journal_CST.log')};$app.SetQuietMode($false)}
Write-Output ($result | ConvertTo-Json)
