#!/usr/bin/env bash
# acct.sh <번호> : Chrome에서 그 번호의 Google 계정으로 Gemini를 연다. 열린 주소를 출력.
cat <<PS | TIMEOUT=90 ~/.claude/tools/winbridge/runjob-limited.sh 2>&1 | tail -2
. D:\\kbridge\\ui.ps1
. D:\\kbridge\\lib.ps1
Start-Process (Get-Process chrome | Where-Object {\$_.MainWindowTitle} | Select-Object -First 1).Path "https://gemini.google.com/u/$1/app"
Start-Sleep 12
\$w = W; foreach (\$e in (All \$w)) { if (\$e.Current.Name -eq "주소창 및 검색창") { try { Write-Output ("URL " + \$e.GetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern).Current.Value) } catch {} } }
PS
