param([double]$FeedX=52.668427,[double]$TipTrim=4.766172,[int]$MeshRatio=10,[int]$NearSteps=10,[int]$EnergyDB=70,[int]$Across=0,[string]$Label='reference_energie70',[switch]$MeshOnly)
$ErrorActionPreference='Stop'
if($Label -notmatch '^[A-Za-z0-9_]+$'){throw 'Invalid trial label'}
if($FeedX -lt 52.15 -or $FeedX -gt 54.8 -or $TipTrim -lt -6 -or $TipTrim -gt 12){throw 'Geometry out of safe bounds'}
$reference=Join-Path $PSScriptRoot 'modeles\Antenne_GEO010_REFERENCE.cst'
$out=Join-Path $PSScriptRoot ('accord868\essais\'+$Label)
if(Test-Path -LiteralPath $out){throw 'Trial exists'}
New-Item -ItemType Directory -Path $out -Force | Out-Null
$app=New-Object -ComObject CSTStudio.Application
$m=$app.OpenFile($reference)
if($null -eq $m){$m=$app.Active3D()}
if($m.GetProjectPath('Project') -notmatch 'Antenne_GEO010_REFERENCE'){throw 'Wrong source project'}
$app.SetQuietMode($true)
$state=[ordered]@{label=$Label;feed_x_mm=$FeedX;tip_trim_mm=$TipTrim;mesh_ratio=$MeshRatio;near_steps=$NearSteps;requested_cells_across=$Across;energy_limit_dB=(-$EnergyDB);source='GEO010 user-selected TD reference';solver='HF Time Domain';mesh_cells=$null;solver_return=$null;status='building';error=$null}
function State {$state | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $out 'etat.json') -Encoding utf8}
try{
 $m.SaveAs((Join-Path $out ($Label+'.cst')),$true)
 $m.StoreParameter('feed_x',$FeedX) | Out-Null
 $m.StoreParameter('tip_trim',$TipTrim) | Out-Null
 if(!$m.Rebuild()){throw 'Geometry rebuild failed'}
 if(($m.Solid()).GetNumberOfShapes() -ne 2){throw 'Unexpected antenna structure'}
 $m.ChangeSolverType('HF Time Domain')
 $mesh=$m.Mesh();$mesh.MeshType('PBA')
 $ms=$m.MeshSettings();$ms.SetMeshType('Hex')
 $ms.Set('StepsPerWaveNear',[string]$NearSteps)
 $ms.Set('StepsPerWaveFar','10')
 $ms.Set('StepsPerBoxNear',[string]$NearSteps)
 $ms.Set('StepsPerBoxFar','1')
 $ms.Set('UseRatioLimitGeometry','1')
 $ms.Set('RatioLimitGeometry',[string]$MeshRatio)
 $ms.Set('MinStepGeometryX','0');$ms.Set('MinStepGeometryY','0');$ms.Set('MinStepGeometryZ','0')
 if($Across -gt 0){
  $lines=New-Object 'System.Collections.Generic.List[string]'
  $lines.Add('With MeshSettings');$lines.Add('.SetMeshType "Hex"')
  $lines.Add('.Set "UseRatioLimitGeometry", "0"');$lines.Add('.Set "UseSameMinStepGeometryXYZ", "0"')
  foreach($axis in @('X','Y','Z')){$lines.Add('.Set "MinStepGeometry'+$axis+'", "0.05"')}
  $lines.Add('End With')
  $xIntervals=@(@(50.499999,51.546391),@(($FeedX-.5),($FeedX+.5)),@(55.482817,56.579037),@(78.403779,79.499999))
  $yIntervals=@(@(-51.5,-50.5),@(-58.05,-57),@(-54.55,-53.5))
  foreach($range in $xIntervals){for($i=1;$i -lt $Across;$i++){$v=($range[0]+($range[1]-$range[0])*$i/$Across).ToString('G17',[cultureinfo]::InvariantCulture);$lines.Add('Mesh.AddAutomeshFixpoint True, False, False, '+$v+', -58, 0')}}
  foreach($range in $yIntervals){for($i=1;$i -lt $Across;$i++){$v=($range[0]+($range[1]-$range[0])*$i/$Across).ToString('G17',[cultureinfo]::InvariantCulture);$lines.Add('Mesh.AddAutomeshFixpoint False, True, False, 60, '+$v+', 0')}}
  for($i=1;$i -lt $Across;$i++){$v=(-.8+.8*$i/$Across).ToString('G17',[cultureinfo]::InvariantCulture);$lines.Add('Mesh.AddAutomeshFixpoint False, False, True, 60, -58, '+$v)}
  if(!$m.AddToHistory('Explicit strip and substrate mesh fixpoints',($lines -join "`n"))){throw 'Native refinement history rejected'}
  $m.ChangeSolverType('HF Time Domain')
 }
 $solver=$m.Solver();$solver.FrequencyRange('0.7','1')
 $solver.SteadyStateLimit([string](-$EnergyDB))
 $solver.SteadyStateDurationType('Number of pulses');$solver.NumberOfPulseWidths('200')
 $solver.MaximumNumberOfThreads('4');$solver.FrequencySamples('6001')
 $mesh.Update();$state.mesh_cells=$mesh.GetNumberOfMeshCells()
 $m.Save();State
 if($state.mesh_cells -gt 100000){throw 'Mesh exceeds native Learning Edition allowance; solver not started'}
 if($MeshOnly){$state.status='mesh_checked_not_solved';return}
 $state.status='solving';State
 $state.solver_return=$solver.Start()
 $m.Save()
 if($state.solver_return -eq 0){throw 'Native solver failure; inspect log'}
 if(!$m.SelectTreeItem('1D Results\S-Parameters\S1,1')){throw 'Missing native S11'}
 foreach($view in @('real','imaginary','magnitudedb')){
  ($m.Plot1D()).PlotView($view);($m.Plot1D()).Plot()
  $ex=$m.ASCIIExport();$ex.Reset();$ex.FileName((Join-Path $out ('S11_'+$view+'.txt')));$ex.Execute()
 }
 ($m.Plot1D()).PlotView('magnitudedb');($m.Plot1D()).Plot();$m.Save()
 $state.status='completed_numerical_validation_pending'
}catch{$state.status='failed';$state.error=$_.Exception.Message;throw}
finally{
 State
 $log=Join-Path $out ($Label+'\Result\Model.log')
 if(Test-Path -LiteralPath $log){Copy-Item -LiteralPath $log -Destination (Join-Path $out 'journal_CST.log')}
 $app.SetQuietMode($false)
}
Write-Output ($state | ConvertTo-Json)
