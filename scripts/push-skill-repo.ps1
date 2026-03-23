$ErrorActionPreference = 'Stop'
$Repo = "C:\Users\61455\.openclaw\workspace"
$RemoteName = "origin"
$RemoteUrl = "git@github.com:meixi111/skill-Repository-by-coder.git"

$hasRemote = git -C $Repo remote | Where-Object { $_ -eq $RemoteName }
if (-not $hasRemote) {
  git -C $Repo remote add $RemoteName $RemoteUrl
} else {
  git -C $Repo remote set-url $RemoteName $RemoteUrl
}

git -C $Repo add skills/feishu-doc-clone exports/feishu-doc-clone.skill scripts/push-skill-repo.ps1
$changes = git -C $Repo diff --cached --name-only
if ($changes) {
  git -C $Repo commit -m "Upgrade feishu doc clone skill to v2.1"
}

git -C $Repo push -u $RemoteName master
