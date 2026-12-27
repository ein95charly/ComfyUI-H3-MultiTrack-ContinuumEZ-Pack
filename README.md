# 🎬 ComfyUI H3 MultiTrack Studio • H3 Director Edition (v2.2 Community Pack)

**🇬🇧 English** | **🇫🇷 Français** *(Studio UI, Tooltips & Workflow Notes natively switch live between **EN | FR | 中文 | ES**)*

---

> ## 🆕 UPDATE v2.2 — What's New / Nouveautés de la mise à jour (2026-12-27)
>
> ### 🇬🇧 What's New in v2.2 (Cinema VSR Upscaler & 1-Click Master Toggle)
> * **💎 Cinema Video Super-Resolution Engine (`RelayVSR 1-Step AI` + `NVIDIA RTX VSR Ultra`)**:
>   * Replaced blurry/waxy 2nd-pass latent upscaling on `720p` renders with a **true chunked OOM-safe Cinema VSR pipeline**!
>   * **`auto` mode** automatically uses **RelayVSR 1-Step Diffusion + Flash Decoder** (`720p → 1080p Full HD` or `1440p 2K` in `< 1 GiB` decode VRAM with razor-sharp skin pores, hair & eyelashes and **zero center-screen tile seam**!) if installed (`Comfy-Org/RelayVSR`), or **NVIDIA RTX VSR Ultra** (`0 GB` download on RTX GPUs!), or the upgraded Euler **H3 3D Latent Upscaler** — while preserving **100% bit-exact `H3 Director Deep Lock 90f` continuity (`MAE = 0.000000`)**!
> * **🔘 Single Master Switch `enable_upscaler` (`false` / `true`) on `MultiTrack Project`**:
>   * **No more toggling `dual` + `enabled_tiling` + `Pass 2` nodes manually!**
>   * Setting **`enable_upscaler = false`** hides all upscaler sub-menus and simultaneously disables the upscaler, tiling, and Pass-2 dependencies.
>   * Setting **`enable_upscaler = true`** opens clean inline controls (`upscale_engine`, `upscale_by` default `1.50` for `720p → 1080p`, `upscale_detail` default `0.55`, and automatic `vram_tiling`). Also removed the 2 obsolete Pass-2 nodes from the canvas (now **21 ultra-clean nodes**!).
> * 🔄 **How to Update in 15 Seconds**: Download **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** from **[Releases](../../releases/latest)** → run **`Install_Dependencies.bat`** targeting `ComfyUI/custom_nodes` → **Restart ComfyUI** + press **`Ctrl + F5`** (and reload `MultiTrack_ContinuumEZ_3LoRA_Community.json`).
>
> ---
>
> ### 🇫🇷 Quoi de neuf dans la v2.2 (Nouvel Upscaler Cinéma VSR & Bouton Unique `false` / `true`)
> * **💎 Nouveau Moteur Cinema Video Super-Resolution (`RelayVSR 1-Step IA` + `NVIDIA RTX VSR Ultra`)** :
>   * Fini le rendu mou ou plastique quand on upscale une base `720p` (causé auparavant par le LoRA Turbo `768p` forcé en Passe 2 avec `sa_solver` `0.50` et le découpage `tiling` au milieu de l'image) !
>   * Le mode **`auto`** sélectionne automatiquement **RelayVSR 1-Step Diffusion + Flash Decoder** (`720p → 1080p Full HD` ou `1440p 2K` avec `< 1 Go` de VRAM au décodage, grain de peau/cheveux ultra-nets et **zéro couture de tiling** !) s'il est présent (`Comfy-Org/RelayVSR`), sinon **NVIDIA RTX VSR Ultra** (`0 Go` à télécharger sur cartes RTX !), sinon le **H3 3D Latent Upscaler** corrigé en `euler` doux — tout en gardant **100 % de la continuité `H3 Director Deep Lock 90f` intacte (`MAE = 0.000000`)** !
> * **🔘 Un Seul Bouton `enable_upscaler` (`false` / `true`) sur `MultiTrack Project`** :
>   * **Plus besoin de régler `dual` + `enabled_tiling` à la main !**
>   * **`false`** masque tous les sous-menus et désactive en même temps l'upscaler et toutes ses dépendances.
>   * **`true`** déploie automatiquement ses réglages dédiés (`upscale_engine`, `upscale_by = 1.50` pour `720p → 1080p`, `upscale_detail = 0.55`, `vram_tiling = auto`). Les 2 anciens nœuds Passe 2 inutiles ont également été retirés du canevas (**21 nœuds épurés**).
> * 🔄 **Mise à jour en 15 secondes** : Téléchargez **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** dans **[Releases](../../releases/latest)** → lancez **`Install_Dependencies.bat`** vers `ComfyUI/custom_nodes` → **Redémarrez ComfyUI** + **`Ctrl + F5`** (et ouvrez le workflow mis à jour).

---

## 🎥 Full Video Tutorial & Demo (Click to Watch on YouTube)

<div align="center">
  <a href="https://www.youtube.com/watch?v=1TDoq3iW6z4" target="_blank">
    <img src="https://img.youtube.com/vi/1TDoq3iW6z4/maxresdefault.jpg" alt="Create Full AI Music Videos & Films in ComfyUI | MiniMax H3 MultiTrack + H3 Director Workflow" width="860" />
  </a>
  <br />
  <a href="https://www.youtube.com/watch?v=1TDoq3iW6z4" target="_blank">
    <img src="https://img.shields.io/badge/%E2%96%B6%EF%B8%8F_Watch_Full_12--Min_Tutorial_%26_1m45s_Demo_on_YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch on YouTube" />
  </a>
</div>

---

## 📦 Download & Security Scan / Téléchargement & Antivirus

* **📥 Direct Download (`.zip` Pack — v2.2)**: Go to **[Releases](../../releases/latest)** on the right and download **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`**.
* **🎬 YouTube Video Guide**: **[Create Full AI Music Videos & Films in ComfyUI | MiniMax H3 MultiTrack + H3 Director](https://www.youtube.com/watch?v=1TDoq3iW6z4)** *(Complete step-by-step setup, `@Tag` character sheets, `🔒` vocal lip-sync, and continuous `1m45s` 7-shot zero-washout showcase!)*
* **🛡️ VirusTotal Scan (0 Detections — 100% Clean & Open-Source)**:  
  👉 https://www.virustotal.com/gui/file/af44eb9719a1b4180c331991ba182d0ac2751f46dfcacaa5abb4934598d039bd?nocache=1 
  *(Both `Install_Dependencies.bat` and `install_dependencies.py` are plain-text scripts you can inspect directly in any text editor or right here on GitHub.)*
* **☕ Support the Project (Optional Donation / Soutenir le partage)** :  
  If this workflow saves you hours of work and you'd like to buy me a coffee / Si ce workflow vous aide et que vous souhaitez soutenir mon travail :  
  👉 **PayPal : https://www.paypal.com/paypalme/ein95charly ❤️

---

## 🇬🇧 English Overview

A complete, lightweight, studio-grade **MiniMax H3** filmmaking & music-video suite for **ComfyUI** — combining a dark-themed **MultiTrack NLE Timeline**, **🔒 H3 Director Deep Lock (`90f / 3.8s` — Long-Take Memory)** bit-exact zero-washout continuity, **1-Click Cinema Video Super-Resolution (`RelayVSR` / `RTX VSR Ultra`)**, **Universal H3 Model Auto-Adaptation**, **Smart `@Tag` Film Bible**, and **Crash-Safe Live Shot Assembly** up to **120+ segments**.

### ✨ Core Features (v2.2)
* **💎 1-Click HD Cinema Video Super-Resolution (`enable_upscaler: false / true`)**:
  * Flip **`enable_upscaler = true`** on `MultiTrack Project` to turn `720p` into crisp **1080p Full HD (`1.50×`)** or **1440p 2K (`2.00×`)** via chunked OOM-safe **RelayVSR 1-Step AI VSR** (optional weights from [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR)), **NVIDIA RTX VSR Ultra** (`0` download on RTX GPUs), or **H3 3D Latent Upscaler** — while **`false`** hides all sub-menus and disables every upscaler dependency at once!
* **🌍 Universal MiniMax H3 Compatibility (Zero Rewiring)**:
  * Works out of the box with **any MiniMax H3 checkpoint worldwide** (*Official BF16 / FP8 / INT8 / NVFP4, Singularity V1 / V2 / V3, FastH3 OmniRef 8-step, custom merges*), **any Qwen3-VL precision**, and **both `CrispVAE` and official `minimax_h3_video_vae`**.
  * Automatically skips the external 8-step Turbo LoRA on pre-distilled checkpoints (`FastH3`), and gracefully falls back if `taeh3` TinyVAE is not installed.
* **🔒 H3 Director Deep Lock (`90f / 3.8s` — Long-Take Memory, `MAE = 0.000000` Zero Washout & Zero Drift!)**:
  * Locks **90 frames (`3.75s` = `27` video + `150` audio tokens)** bit-exact (`MAE = 0.000000`, **zero VAE round-trips**) + **`0.04` DiT prefix noise aug** + **1.5s cosine seam LUT decay** across **60–120+ segments (`15–30 minutes`)** — **including on `🔒 Lock Audio` Music Videos**!
* **🎵 Music Video Vocal Lock (`🔒 Lock Audio`) & 48kHz Cinema Master**:
  * Drop any song with vocals (mono or stereo) onto an audio track and click **`🔒 Lock Audio`**: MiniMax H3 preserves your original studio music 100% untouched and lip-syncs your singer frame-by-frame across unlimited 15s segments.
* **📖 Smart `@Tag` Film Bible & Voice Prints (`@Face` → Native `<Subject 1>`)**:
  * Tag character sheets (`@Body`, `@Face`) and optional 15s voice prints (`@Voice_Hero`) once. Typing `@Face` in any shot prompt automatically wires **only** cited reference images and sends native `<Subject 1>` / `<Picture X>` tokens!
* **✨ `+Multi` Batch Segments (Up to 120 Shots), Shared Image Pre-Load & Sequential Prompt Wizard**:
  * Pre-load photos/music directly on the empty timeline screen, or click **`✨ +Multi`** to attach shared reference images once, create up to **120 segments** (or 1-click **`🎵 Match Audio Track`**), and paste your prepared prompts one-by-one (`Ctrl+V` auto-advances!).
* **📋 Smart Sequential Queue (`1→N`), Surgical Retakes (`Take +1`) & Lossless Stream-Copy Combine**:
  * Every finished shot integrates **live one-by-one** into `Project Video Combine` and `Save Final Film` with crash-safe disk persistence, lossless `-c:v copy` FFmpeg assembly (`~3.5s` for 65 segments), and `+faststart` instant playback.

### 🛠️ 1-Click Installation & Update
1. Download and unzip **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** from **[Releases](../../releases/latest)**.
2. Run **`Install_Dependencies.bat`** (Windows) or `python install_dependencies.py` (Linux/macOS) and select your **`ComfyUI/custom_nodes`** folder.
3. **Restart ComfyUI completely** and refresh your browser (`Ctrl+F5`), then open **`MultiTrack_ContinuumEZ_3LoRA_Community.json`**.
4. Open **`Guide_MultiTrack_ContinuumEZ_4Langs.html`** for the full 4-language interactive guide & optional model links!

---

## 🇫🇷 Présentation en Français

Une suite complète, moderne et légère de réalisation de **films longs et clips musicaux MiniMax H3** pour **ComfyUI** : **Timeline MultiTrack thème sombre**, continuité longue durée **🔒 H3 Director Deep Lock (`90f / 3.8s`)**, **Super-Résolution Vidéo Cinéma 1-clic (`RelayVSR` / `RTX VSR Ultra`)**, **Compatibilité H3 Universelle**, **Bible du Film `@Tag`**, et **Assemblage Live Sans Perte** jusqu'à **120+ segments**.

### ✨ Points Forts (v2.2)
* **💎 Super-Résolution Vidéo Cinéma en 1 Clic (`enable_upscaler: false / true`)** :
  * Un seul bouton sur `MultiTrack Project` : sur **`false`**, l'upscaler et tous ses sous-menus/dépendances sont désactivés et masqués ; sur **`true`**, il active automatiquement le meilleur moteur installé (**RelayVSR 1-Step IA** via [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR), **NVIDIA RTX VSR Ultra** sans téléchargement sur GPU RTX, ou **H3 3D Latent**) pour passer du `720p` au **1080p Full HD (`1.50×`)** ou **1440p 2K (`2.00×`)** sans couture ni perte de continuité !
* **🌍 Compatibilité MiniMax H3 Universelle (Zéro Recâblage)** : tous modèles H3 (*BF16 / FP8 / INT8 / NVFP4, Singularity, FastH3*), CrispVAE ou Video VAE officiel, et bypass auto du LoRA Turbo sur modèles déjà distillés.
* **🔒 H3 Director Deep Lock (`90f / 3.8s` — Zéro Délavage & Zéro Assombrissement sur 60–120+ Segments !)**.
* **🎵 Clips Musicaux (`🔒 Lock Audio`), Bible `@Tag` & Assistant `✨ +Multi` (jusqu'à 120 plans + Images Partagées)**.
* **💾 Sauvegarde Disque Anti-Plantage & Assemblage FFmpeg Sans Perte (`-c:v copy` + `+faststart`)**.

### 🛠️ Installation ou Mise à jour en 1 clic
1. Décompressez **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** depuis **[Releases](../../releases/latest)**.
2. Lancez **`Install_Dependencies.bat`** (Windows) ou `python install_dependencies.py` en ciblant **`ComfyUI/custom_nodes`**.
3. **Redémarrez complètement ComfyUI** + **`Ctrl + F5`**, puis ouvrez **`MultiTrack_ContinuumEZ_3LoRA_Community.json`**.

---

## 📜 Version History / Historique des Versions

* **`v2.2` (Current — Cinema VSR Upscaler & 1-Click Master Toggle)**: New chunked OOM-safe Cinema VSR engine (`RelayVSR 1-Step AI` + `NVIDIA RTX VSR Ultra` + Euler-fixed `H3 Latent Dual`), unified `enable_upscaler` (`false` / `true`) DynamicCombo hiding/disabling all upscaler dependencies when `false`, and streamlined 21-node workflow canvas.
* **`v2.1` (Long-Film & `+Multi` Shared Images Update)**: `+Multi` upgraded up to 120 segments with Shared Reference Image import + Empty Timeline Quick-Start Dock; zero cumulative exposure drift over 60–120+ segments (`1.5s` cosine seam LUT decay); lossless FFmpeg `-c:v copy` stream-copy + `+faststart`; fixed `Project Video Combine` `NameError`.
* **`v2.0` (Major Architecture Release)**: Introduced `H3 Director Deep Lock (90f / 3.8s)` bit-exact continuity (`MAE = 0.000000`), Universal MiniMax H3 auto-adaptation, removed Spectrum degradation, Smart `1→N` queue, and 4-language Dark Cinema UI.
* **`v1.0` (Initial Community Release)**: MultiTrack Studio timeline, `@Tag` Film Bible, 3 optional LoRAs, and 1-click installer.

---

### 🙏 Credits
* Base Timeline Architecture: [ComfyUI-Easy-Media](https://github.com/yolain/ComfyUI-Easy-Media)
* Utilities, VSR & VAE: [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes) • [ComfyUI-H3-CrispVAE](https://github.com/dheeai/ComfyUI-H3-CrispVAE) • [Comfy-Org RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR)
