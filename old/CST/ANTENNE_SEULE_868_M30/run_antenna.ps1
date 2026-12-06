param([double]$FeedX=52.95,[double]$TipTrim=0,[int]$Passes=5,[string]$Label='reference_868', [switch]$Sweep,[switch]$FacePort,[switch]$PlanarMesh,[string]$ReferenceProject=(Join-Path $PSScriptRoot 'modeles\Antenne_seule_868_reference.cst'))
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
$result=[ordered]@{label=$Label;feed_x_mm=$FeedX;tip_trim_mm=$TipTrim;passes_max=$Passes;frequency_GHz=.868;port_type=$(if($FacePort){'face_0.6mm'}else{'edge'});planar_mesh=[bool]$PlanarMesh;solver_return=$null;status='running';S11_real=$null;S11_imag=$null;S11_dB=$null}
function State {$result | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $out 'etat.json') -Encoding utf8}
try{
 $m.SaveAs((Join-Path $out "$Label.cst"),$true)
 $m.StoreParameter('feed_x',$FeedX)
 $m.StoreParameter('tip_trim',$TipTrim)
 if(!$m.Rebuild()){throw 'Geometry rebuild failed'}
 if($FacePort){
 $face=@'
Pick.ClearAllPicks
Pick.AddEdge feed_x-0.3, -58.3, 0.035, feed_x+0.3, -58.3, 0.035
Pick.AddEdge feed_x-0.3, -60.75, 0.035, feed_x+0.3, -60.75, 0.035
With DiscreteFacePort
.Reset
.PortNumber "1"
.Type "SParameter"
.Impedance "50"
.VoltageAmplitude "1"
.SetP1 "True", "feed_x", "-58.3", "0.035"
.SetP2 "True", "feed_x", "-60.75", "0.035"
.LocalCoordinates "False"
.InvertDirection "False"
.CenterEdge "True"
.Monitor "False"
.Create
End With
'@
 if(!$m.AddToHistory('Finite width 0.6mm face feed at same terminals',$face)){throw 'CST rejected face port'}
 }
 $fd=$m.FDSolver()
 $fd.Reset()
 $fd.SetMethod('Tetrahedral','Discrete samples only')
 $fd.OrderTet('Second')
 $fd.AccuracyTet('1e-6')
 $fd.Type('Direct')
 $fd.MeshAdaptionTet('True')
 $fd.Stimulation('All','1')
 $fd.AddSampleInterval('0.868','0.868','1','Single','False')
 if($Sweep){
   $fd.SetMethod('Tetrahedral','General purpose')
   $fd.AddSampleInterval('0.868','0.868','1','Single','True')
   $fd.AddSampleInterval('0.8','0.94','','Automatic','False')
   $fd.SetNumberOfResultDataSamples('1401')
   $fd.SetSweepThreshold('S-Parameters','0.0001')
   $fd.UseSweepThreshold('S-Parameters','True')
 }
 $ad=$m.MeshAdaption3D()
 $ad.SetType('HighFrequencyTet')
 if($PlanarMesh){
   $mesh=@'
With MeshSettings
.SetMeshType "Tet"
.Set "VolMeshGradation", "1.5"
.Set "SrfMeshGradation", "1.5"
.SetMeshType "Unstr"
.Set "OptimizeForPlanarStructures", "1"
End With
'@
   if(!$m.AddToHistory('CST planar antenna mesh profile',$mesh)){throw 'CST rejected planar mesh settings'}
   $ad.SetType('HighFrequencyTet')
   $ad.SetAdaptionStrategy('Energy')
 }
 $ad.MinPasses([string]$Passes)
 $ad.MaxPasses([string]$Passes)
 $ad.MaxDeltaS('0.002')
 $m.Save()
 State
 $result.solver_return=$fd.Start()
 $m.Save()
 if($result.solver_return -eq 0){throw 'CST solve failed; inspect native Model.log'}
 if(!$m.SelectTreeItem('1D Results\S-Parameters\S1,1')){throw 'Native S11 missing'}
 foreach($view in @('real','imaginary','magnitudedb')){
   ($m.Plot1D()).PlotView($view)
   ($m.Plot1D()).Plot()
   $ex=$m.ASCIIExport();$ex.Reset();$ex.FileName((Join-Path $out "S11_$view.txt"));$ex.Execute()
 }
 $result.status='solve_complete_numerical_validation_pending'
 if(!$Sweep){
   $reline=(Get-Content (Join-Path $out 'S11_real.txt') | Where-Object {$_ -match '^\s*0\.868\s+'})
   $imline=(Get-Content (Join-Path $out 'S11_imaginary.txt') | Where-Object {$_ -match '^\s*0\.868\s+'})
   $result.S11_real=[double]::Parse(($reline.Trim() -split '\s+')[1],[cultureinfo]::InvariantCulture)
   $result.S11_imag=[double]::Parse(($imline.Trim() -split '\s+')[1],[cultureinfo]::InvariantCulture)
   $result.S11_dB=10*[Math]::Log10($result.S11_real*$result.S11_real+$result.S11_imag*$result.S11_imag)
 }
 $m.Save()
}catch{$result.status='failed';$result.error=$_.Exception.Message;throw}
finally{State;$app.SetQuietMode($false)}
Write-Output ($result | ConvertTo-Json)
