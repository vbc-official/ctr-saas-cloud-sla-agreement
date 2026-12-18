<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-saas-cloud-sla-agreement.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-saas-cloud-sla-agreement'
)

$ErrorActionPreference = 'Stop'
$SkillId = '106'
$SkillSlug = 'ctr-saas-cloud-sla-agreement'
$RepoUrl = 'https://github.com/vbc-official/ctr-saas-cloud-sla-agreement.git'

$RequiredInputs = @(
    @{ Field = 'Nhà cung cấp SaaS & Khách hàng'; Detail = 'Thông tin pháp nhân, tên sản phẩm phần mềm, tên miền/hệ thống triển khai.' },
    @{ Field = 'Gói dịch vụ & Thông số tài nguyên'; Detail = 'Số lượng user/chi nhánh, dung lượng lưu trữ, băng thông, module tính năng.' },
    @{ Field = 'Giá cước & Chu kỳ thanh toán'; Detail = 'Phí khởi tạo (nếu có), phí thuê bao định kỳ, cơ chế tăng giá khi gia hạn.' },
    @{ Field = 'Cam kết SLA (Uptime & Support)'; Detail = 'Tỷ lệ Uptime cam kết (99.5% - 99.9%), lịch bảo trì định kỳ, mức bồi hoàn Service Credit.' },
    @{ Field = 'Chính sách dữ liệu & Chấm dứt'; Detail = 'Tần suất sao lưu (Backup), thời gian lưu giữ và xuất trả dữ liệu sau khi hủy gói.' }
)
$Checklist = @(
    'Hợp đồng dịch vụ Cloud/SaaS chuẩn pháp lý và thực tiễn vận hành phần mềm.',
    'Phụ lục SLA quy định rõ công thức Uptime, thời gian hỗ trợ và bảng Service Credit.',
    'Điều khoản Bảo vệ dữ liệu cá nhân và quy trình Offboarding xuất trả dữ liệu.',
    'Điều khoản giới hạn trách nhiệm và quyền tạm ngưng dịch vụ khi quá hạn thanh toán.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng dịch vụ Cloud/SaaS kèm cam kết chất lượng SLA'
            Category = 'Hợp đồng B2B & Hành chính Nghị định 30/2020'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
