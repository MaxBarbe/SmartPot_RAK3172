param([double]$FeedX=52.95,[double]$TipTrim=0,[int]$Passes=5,[ValidateSet('First','Second','Third','Fourth')][string]$Order='Second',[string]$Label='reference_868', [switch]$Sweep,[string]$ReferenceProject=(Join-Path $PSScriptRoot 'modeles\Antenne_feuille_reference.cst'))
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
$result=[ordered]@{label=$Label;feed_x_mm=$FeedX;tip_trim_mm=$TipTrim;passes_max=$Passes;frequency_GHz=.868;port_type='face_1mm_physical_edges';metal_model='opaque_lossy_sheet';basis_order=$Order;solver_return=$null;status='running';S11_real=$null;S11_imag=$null;S11_dB=$null}
function State {$result | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $out 'etat.json') -Encoding utf8}
try{
 $m.SaveAs((Join-Path $out "$Label.cst"),$true)
 $m.StoreParameter('feed_x',$FeedX)
 $m.StoreParameter('tip_trim',$TipTrim)
 if(!$m.Rebuild()){throw 'Geometry rebuild failed'}
 if(($m.Solid()).GetNumberOfShapes() -ne 2){throw 'Expected one substrate and one connected copper sheet'}
 $fd=$m.FDSolver()
 $fd.Reset()
 $fd.SetMethod('Tetrahedral','Discrete samples only')
 $fd.OrderTet($Order)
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
 $ad.MinPasses('2')
 $ad.MaxPasses([string]$Passes)
 $ad.MaxDeltaS('0.001')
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
 Copy-Item -LiteralPath (Join-Path $out ($Label+'\Result\Model.log')) -Destination (Join-Path $out 'journal_CST.log')
}catch{$result.status='failed';$result.error=$_.Exception.Message;throw}
finally{State; $log=Join-Path $out ($Label+'\Result\Model.log');if(Test-Path -LiteralPath $log){Copy-Item -LiteralPath $log -Destination (Join-Path $out 'journal_CST.log')};$app.SetQuietMode($false)}
Write-Output ($result | ConvertTo-Json)
