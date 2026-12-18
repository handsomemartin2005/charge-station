. ./.v8speech/env.ps1
& $py .v8speech/build.py
if ($LASTEXITCODE) {throw 'build failed'}
$file=(Resolve-Path '汇报材料/北京公共充电研究_V8逐页解说稿.docx').Path
$w=New-Object -ComObject Word.Application
$w.Visible=$false
$w.DisplayAlerts=0
try {$d=$w.Documents.Open($file,$false,$true); $d.ExportAsFixedFormat($file.Replace('.docx','.pdf'),17);$d.Close(0)}finally{$w.Quit()}
