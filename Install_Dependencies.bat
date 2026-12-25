@echo off
setlocal
chcp 65001 >nul
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "H3EZ_BAT_SELF=%~f0"
title H3 MultiTrack Studio - Continuum-EZ Dependency Installer
powershell -NoProfile -ExecutionPolicy Bypass -STA -Command "$p=$env:H3EZ_BAT_SELF; $lines=[System.IO.File]::ReadAllLines($p,[System.Text.Encoding]::UTF8); $idx=[Array]::IndexOf($lines,'# --- PS1_START ---'); $code=($lines[($idx+1)..($lines.Length-1)] -join [char]10); Invoke-Expression $code"
set "H3EZ_RC=%ERRORLEVEL%"
echo.
pause
exit /b %H3EZ_RC%

# --- PS1_START ---
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $p
$pyScript  = Join-Path $scriptDir "install_dependencies.py"
if (-not (Test-Path -LiteralPath $pyScript)) {
    Write-Host "[ERROR] install_dependencies.py not found in $scriptDir" -ForegroundColor Red
    exit 1
}

# Detect OS language (FR / ZH / ES / EN)
$uiLang = (Get-UICulture).TwoLetterISOLanguageName.ToLower()
switch ($uiLang) {
    "fr" {
        $dlgTitle   = "Ciblez votre dossier ComfyUI/custom_nodes"
        $hdrText    = "H3 MULTITRACK STUDIO • CONTINUUM-EZ — INSTALLATION DES DÉPENDANCES"
        $subText    = "Une fenêtre vient de s'ouvrir : sélectionnez votre dossier 'ComfyUI\custom_nodes' pour tout installer automatiquement."
        $askManual  = "Ou collez directement le chemin de votre dossier custom_nodes (Entrée pour annuler) : "
        $cancelText = "Installation annulée."
        $noPyText   = "[ERREUR] Impossible de trouver python.exe pour cette installation ComfyUI."
    }
    "zh" {
        $dlgTitle   = "请选择您的 ComfyUI/custom_nodes 文件夹"
        $hdrText    = "H3 多轨导演工作台 • CONTINUUM-EZ — 一键安装全部依赖"
        $subText    = "请在弹出的窗口中选择您的 'ComfyUI\custom_nodes' 文件夹，随后将自动安装全部插件与依赖。"
        $askManual  = "或者在此直接粘贴 custom_nodes 文件夹路径（按回车取消）："
        $cancelText = "已取消安装。"
        $noPyText   = "[错误] 未能在该 ComfyUI 目录附近找到 python.exe。"
    }
    "es" {
        $dlgTitle   = "Selecciona tu carpeta ComfyUI/custom_nodes"
        $hdrText    = "H3 MULTITRACK STUDIO • CONTINUUM-EZ — INSTALADOR DE DEPENDENCIAS"
        $subText    = "Selecciona tu carpeta 'ComfyUI\custom_nodes' en la ventana emergente para instalar todo automáticamente."
        $askManual  = "O pega directamente la ruta de tu carpeta custom_nodes (Intro para cancelar): "
        $cancelText = "Instalación cancelada."
        $noPyText   = "[ERROR] No se encontró python.exe en esta instalación de ComfyUI."
    }
    default {
        $uiLang     = "en"
        $dlgTitle   = "Select your ComfyUI/custom_nodes folder"
        $hdrText    = "H3 MULTITRACK STUDIO • CONTINUUM-EZ — 1-CLICK DEPENDENCY INSTALLER"
        $subText    = "Please select your 'ComfyUI\custom_nodes' folder in the dialog window to install everything automatically."
        $askManual  = "Or paste your custom_nodes folder path directly (press Enter to cancel): "
        $cancelText = "Installation cancelled."
        $noPyText   = "[ERROR] Could not locate python.exe for this ComfyUI installation."
    }
}

Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "  $hdrText" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "  $subText" -ForegroundColor Gray
Write-Host ""

# Modern Windows Explorer Folder Picker (IFileOpenDialog with FOS_PICKFOLDERS)
$modernPickerCode = @"
using System;
using System.Runtime.InteropServices;

public static class ModernFolderPicker {
    [ComImport, Guid("DC1C5A9C-E88A-4dde-A5A1-60F82A20AEF7")]
    private class FileOpenDialogRCW { }

    [ComImport, Guid("42f85136-db7e-439c-85f1-e4075d135fc8"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IFileOpenDialog {
        [PreserveSig] int Show(IntPtr parent);
        void SetFileTypes();
        void SetFileTypeIndex();
        void Advise();
        void Unadvise();
        void SetOptions(uint fos);
        void GetOptions(out uint pfos);
        void SetDefaultFolder();
        void SetFolder(IShellItem psi);
        void GetFolder();
        void GetCurrentSelection();
        void SetFileName();
        void GetFileName();
        void SetTitle([MarshalAs(UnmanagedType.LPWStr)] string pszTitle);
        void SetOkButtonLabel();
        void SetFileNameLabel();
        void GetResult(out IShellItem ppsi);
    }

    [ComImport, Guid("43826D1E-E718-42EE-BC55-A1E261C37BFE"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IShellItem {
        void BindToHandler();
        void GetParent();
        void GetDisplayName(uint sigdnName, [MarshalAs(UnmanagedType.LPWStr)] out string ppszName);
    }

    [DllImport("user32.dll")]
    private static extern IntPtr GetForegroundWindow();

    public static string Pick(string title) {
        IFileOpenDialog dialog = (IFileOpenDialog)new FileOpenDialogRCW();
        uint options;
        dialog.GetOptions(out options);
        // FOS_PICKFOLDERS (0x20) | FOS_FORCEFILESYSTEM (0x40) | FOS_PATHMUSTEXIST (0x800)
        dialog.SetOptions(options | 0x20u | 0x40u | 0x800u);
        dialog.SetTitle(title);
        int hr = dialog.Show(GetForegroundWindow());
        if (hr != 0) return null;
        IShellItem item;
        dialog.GetResult(out item);
        string path;
        item.GetDisplayName(0x80058000u, out path);
        return path;
    }
}
"@

$selectedPath = $null
try {
    Add-Type -TypeDefinition $modernPickerCode -ErrorAction Stop
    $selectedPath = [ModernFolderPicker]::Pick($dlgTitle)
} catch {
    try {
        Add-Type -AssemblyName System.Windows.Forms
        $fb = New-Object System.Windows.Forms.FolderBrowserDialog
        $fb.Description = $dlgTitle
        $fb.ShowNewFolderButton = $true
        $topForm = New-Object System.Windows.Forms.Form
        $topForm.TopMost = $true
        if ($fb.ShowDialog($topForm) -eq [System.Windows.Forms.DialogResult]::OK) {
            $selectedPath = $fb.SelectedPath
        }
        $topForm.Dispose()
    } catch {}
}

if ([string]::IsNullOrWhiteSpace($selectedPath)) {
    $manual = Read-Host $askManual
    $manual = $manual.Trim().Trim('"').Trim("'")
    if ([string]::IsNullOrWhiteSpace($manual)) {
        Write-Host $cancelText -ForegroundColor Yellow
        exit 0
    }
    $selectedPath = $manual
}

$selectedPath = [System.IO.Path]::GetFullPath($selectedPath)

# Locate ComfyUI's Python relative to the chosen folder
function Find-ComfyPython([string]$targetFolder) {
    $cur = Get-Item -LiteralPath $targetFolder -ErrorAction SilentlyContinue
    $dirs = @()
    if ($null -ne $cur) {
        $dirs += $cur.FullName
        if ($null -ne $cur.Parent) {
            $dirs += $cur.Parent.FullName
            if ($null -ne $cur.Parent.Parent) {
                $dirs += $cur.Parent.Parent.FullName
                if ($null -ne $cur.Parent.Parent.Parent) {
                    $dirs += $cur.Parent.Parent.Parent.FullName
                }
            }
        }
    }
    $rels = @(
        ".venv\Scripts\python.exe",
        "venv\Scripts\python.exe",
        "python_embeded\python.exe",
        "python_embedded\python.exe",
        "standalone-env\python.exe",
        "env\Scripts\python.exe",
        "ComfyUI\.venv\Scripts\python.exe",
        "ComfyUI\venv\Scripts\python.exe"
    )
    foreach ($d in $dirs) {
        foreach ($r in $rels) {
            $cand = Join-Path $d $r
            if (Test-Path -LiteralPath $cand) {
                return $cand
            }
        }
    }
    $sysPy = Get-Command python -ErrorAction SilentlyContinue
    if ($null -ne $sysPy) { return $sysPy.Source }
    return $null
}

$comfyPy = Find-ComfyPython $selectedPath
if ([string]::IsNullOrWhiteSpace($comfyPy)) {
    Write-Host $noPyText -ForegroundColor Red
    exit 1
}

$env:H3EZ_COMFY_PYTHON = $comfyPy
& $comfyPy $pyScript --target "$selectedPath" --lang "$uiLang"
exit $LASTEXITCODE
