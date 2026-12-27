# 🎬 ComfyUI H3 MultiTrack Studio • H3 Director Edition (v2.1 Community Pack)

**🇬🇧 English** | **🇫🇷 Français** *(Studio UI, Tooltips & Workflow Notes natively switch live between **EN | FR | 中文 | ES**)*

---

> ## 🆕 UPDATE v2.1 — What's New / Nouveautés de la mise à jour (2026-12-27)
>
> ### 🇬🇧 What's New in v2.1 (Minor Feature & Long-Film Update)
> * **✨ Upgraded `+Multi` Batch Wizard (Up to 120 Segments + Shared Reference Images)**:
>   * Import **Shared Reference Images** (`Picture 1`, `Picture 2`...) directly inside the **`✨ +Multi`** dialog so all newly created shots automatically receive your character/set references at once — plus a new **Quick-Start Studio Dock** on the empty timeline (`0 segments`) to pre-load photos & music before creating any shot!
>   * Raised batch creation limit up to **120 segments (~30 minutes of film)** with quick-pick chips (`2, 3, 5, 10, 15, 30, 60`).
> * **🎞️ True Long-Film Engine (60–120+ Segments with Zero Exposure Drift)**:
>   * Eliminated cumulative H.264 `yuv420p` darkening across long chains via a smooth `1.5s` (`36f`) raised-cosine seam LUT decay — shot tails preserve **100% pure native `VAEDecode` brightness** (`0.000000` cumulative drift verified at Segment 65+!).
> * **⚡ Instant Lossless FFmpeg Stream-Copy (`-c:v copy`) & `+faststart` Export**:
>   * Assembles 60+ segments in **`~3.5s` with zero video re-encoding loss** (both standard films and `🔒 Lock Audio` Music Videos), smart 12-clip chunked trimming (never hits Windows' 32K CLI limit, compatible with FFmpeg 4–8+), `ffprobe`/audio caching, and **`< 0.1s` `+faststart` Save Final Film**.
> * **🛠️ Fixed `Project Video Combine` Multi-Shot Error**: Fixed a `NameError` (`get_latest_assembled_h3_video`) at the end of multi-segment runs + full 93-file codebase audit.
> * 🔄 **Updating from v2.0?** Download **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** from **[Releases](../../releases/latest)** → run **`Install_Dependencies.bat`** targeting your `ComfyUI/custom_nodes` folder → **Restart ComfyUI** + press **`Ctrl + F5`**. *(Fully compatible with your existing v2.0 projects!)*
>
> ---
>
> ### 🇫🇷 Quoi de neuf dans la v2.1 (Mise à jour Fonctionnalités & Longs-Métrages)
> * **✨ Assistant `+Multi` enrichi (Jusqu'à 120 segments + Import d'Images Partagées intégré)** :
>   * Importez vos **Images de Référence Partagées** directement dans la fenêtre **`✨ +Multi`** pour qu'elles s'ajoutent automatiquement à tous vos plans créés d'un coup — ainsi qu'un nouveau **Dock de Démarrage Rapide** sur l'écran vide (`0 segment`) pour pré-charger photos et musique dès l'ouverture !
>   * Plafond relevé à **120 segments (~30 min de film)** avec boutons rapides (`2, 3, 5, 10, 15, 30, 60`).
> * **🎞️ Moteur Long-Métrage 60–120+ Segments (Zéro Assombrissement Cumulatif)** :
>   * Suppression totale de la dérive lumineuse liée à la quantification MP4 grâce à un fondu cosinus `1.5s` (`36f`) sur le raccord : la fin de chaque plan conserve **100 % de sa luminosité `VAEDecode` native** (`0.000000` dérive même au-delà de 65 segments !).
> * **⚡ Assemblage FFmpeg Sans Perte (`-c:v copy`) & Lecture `+faststart` Instantanée** :
>   * Assemblage de 60+ segments en **`~3.5s` sans ré-encodage vidéo**, découpe par blocs de 12 clips (aucune limite Windows 32K caractères, compatible FFmpeg 4 à 8+), cache `ffprobe`/audio, et sauvegarde finale **`+faststart` en `< 0.1s`**.
> * **🛠️ Correctif `Project Video Combine`** : résolution du `NameError` en fin de génération multi-segments + audit complet des 93 fichiers Python.
> * 🔄 **Mise à jour depuis la v2.0 ?** Téléchargez **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** dans **[Releases](../../releases/latest)** → lancez **`Install_Dependencies.bat`** en ciblant `ComfyUI/custom_nodes` → **Redémarrez ComfyUI** + faites **`Ctrl + F5`**. *(100 % compatible avec vos projets v2.0 existants !)*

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

* **📥 Direct Download (`.zip` Pack — v2.1)**: Go to **[Releases](../../releases/latest)** on the right and download **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`**.
* **🎬 YouTube Video Guide**: **[Create Full AI Music Videos & Films in ComfyUI | MiniMax H3 MultiTrack + H3 Director](https://www.youtube.com/watch?v=1TDoq3iW6z4)** *(Complete step-by-step setup, `@Tag` character sheets, `🔒` vocal lip-sync, and continuous `1m45s` 7-shot zero-washout showcase!)*
* **🛡️ VirusTotal Scan (0 Detections — 100% Clean & Open-Source)**:  
  👉 https://www.virustotal.com/gui/file/af44eb9719a1b4180c331991ba182d0ac2751f46dfcacaa5abb4934598d039bd?nocache=1  
  *(Both `Install_Dependencies.bat` and `install_dependencies.py` are plain-text scripts you can inspect directly in any text editor or right here on GitHub.)*
* **☕ Support the Project (Optional Donation / Soutenir le partage)** :  
  If this workflow saves you hours of work and you'd like to buy me a coffee / Si ce workflow vous aide et que vous souhaitez soutenir mon travail :  
  👉 **PayPal :https://www.paypal.com/paypalme/ein95charly❤️

---

## 🇬🇧 English Overview

A complete, lightweight, studio-grade **MiniMax H3** filmmaking & music-video suite for **ComfyUI** — combining a dark-themed **MultiTrack NLE Timeline**, **🔒 H3 Director Deep Lock (`90f / 3.8s` — Long-Take Memory)** bit-exact zero-washout continuity, **Universal H3 Model Auto-Adaptation**, **Smart `@Tag` Film Bible**, and **Crash-Safe Live Shot Assembly** up to **120+ segments**.

### ✨ Core Features (v2.1)
* **🌍 Universal MiniMax H3 Compatibility (Zero Rewiring)**:
  * Works out of the box with **any MiniMax H3 checkpoint worldwide** (*Official BF16 / FP8 / INT8 / NVFP4, Singularity V1 / V2 / V3, FastH3 OmniRef 8-step, custom merges*) and **any Qwen3-VL precision**.
  * One universal Video VAE loader natively supports **both `CrispVAE` (INT8/BF16) and the official `minimax_h3_video_vae`**.
  * Automatically skips the external 8-step Turbo LoRA if your chosen checkpoint is already pre-distilled (e.g. `FastH3`), and gracefully falls back if `taeh3` TinyVAE is not installed.
* **🔒 H3 Director Deep Lock (`90f / 3.8s` — Long-Take Memory, `MAE = 0.000000` Zero Washout & Zero Drift!)**:
  * Locks **90 frames (`3.75s` = `27` video + `150` audio tokens on the exact `39 + 51k` joint AV grid)** bit-exact (`MAE = 0.000000`, **zero VAE re-encoding round-trips**) combined with **`0.04` DiT attention prefix noise augmentation** and **1.5s cosine seam LUT decay** so motion never freezes and contrast, skin texture, and lighting remain 100% pure across **60–120+ segments (`15–30 minutes`)** — **including on `🔒 Lock Audio` Music Videos**!
* **🎵 Music Video Vocal Lock (`🔒 Lock Audio`) & 48kHz Cinema Master**:
  * Drop any song with vocals (mono or stereo) onto an audio track and click **`🔒 Lock Audio`**: MiniMax H3 preserves your original studio music 100% untouched and lip-syncs your singer frame-by-frame across unlimited 15s segments.
* **📖 Smart `@Tag` Film Bible & Voice Prints (`@Face` → Native `<Subject 1>`)**:
  * Tag character sheets (`@Body`, `@Face`) and optional 15s voice prints (`@Voice_Hero`) once. Typing `@Face` in any shot prompt automatically wires **only** cited reference images for that shot and translates them into MiniMax's native `<Subject 1>` / `<Picture X>` tokens!
* **✨ `+Multi` Batch Segments (Up to 120 Shots), Shared Image Pre-Load & Sequential Prompt Wizard**:
  * Pre-load photos/music directly on the empty timeline screen, or click **`✨ +Multi`** to attach shared reference images once, create up to **120 segments** (or 1-click **`🎵 Match Audio Track`** to slice an entire song automatically!), and paste your prepared prompts one-by-one (`Ctrl+V` auto-advances to the next shot!).
* **📋 Smart Sequential Multi-Shot Queue (`1→N`) & Surgical Retakes (`Take +1`)**:
  * Click **`📋 1→N`** to queue your entire timeline sequentially (each shot automatically waits for the previous shot's H3 Director latent context), or **right-click any segment → `Queue New Take (Take +1)`** to re-roll **only** that single shot with a fresh seed without touching the rest of your film!
* **💾 Crash-Safe Disk Persistence & Lossless Stream-Copy `Project Video Combine`**:
  * Every finished shot integrates **live one-by-one** into `Project Video Combine` and `Save Final Film` while remaining shots render.
  * All generated takes persist automatically on disk — even after a ComfyUI restart or crash — with lossless `-c:v copy` FFmpeg **`▶ Combine`** (`~3.5s` even for 65 segments, works while GPU is busy!) and `+faststart` instant playback.
* **🎨 3 Optional LoRA Slots (`Ctrl+B`), 3D Latent Upscaler & Live 4-Language UI**:
  * Toggle up to 3 community style/action LoRAs with `Ctrl+B`, enable optional `1.5×` 3D-Conv Latent Upscaling, and switch the dark cinema UI + canvas notes live between **English, Français, 中文, and Español**.

### 🛠️ 1-Click Installation & Update
1. Download and unzip **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** from **[Releases](../../releases/latest)**.
2. Run **`Install_Dependencies.bat`** (Windows) or `python install_dependencies.py` (Linux/macOS).
3. Select your **`ComfyUI/custom_nodes`** folder when prompted — the installer automatically installs or updates:
   * `ComfyUI-H3-MultiTrack-ContinuumEZ` *(v2.1 — MultiTrack Dark Studio + H3 Director Deep Lock + Long-Film Engine + Universal H3 Adapter)*
   * [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes)
   * [ComfyUI-H3-CrispVAE](https://github.com/dheeai/ComfyUI-H3-CrispVAE)
   * Required Python packages + copies **`MultiTrack_ContinuumEZ_3LoRA_Community.json`** into `ComfyUI/user/default/workflows/`.
4. **Restart ComfyUI completely** and refresh your browser (`Ctrl+F5`), then open **`MultiTrack_ContinuumEZ_3LoRA_Community.json`**.
5. Open **`Guide_MultiTrack_ContinuumEZ_4Langs.html`** (or check the built-in workflow Note) for optional base model Hugging Face links!

---

## 🇫🇷 Présentation en Français

Une suite complète, moderne et légère de réalisation de **films longs et clips musicaux MiniMax H3** pour **ComfyUI** : **Timeline MultiTrack thème sombre**, continuité longue durée **🔒 H3 Director Deep Lock (`90f / 3.8s` — Mémoire Long-Plan zéro dérive jusqu'à 120+ segments)**, **Compatibilité H3 Universelle**, **Bible du Film `@Tag`**, et **Assemblage Live Sans Perte Anti-Plantage**.

### ✨ Points Forts (v2.1)
* **🌍 Compatibilité MiniMax H3 Universelle (Zéro Recâblage)** :
  * Fonctionne immédiatement avec **toutes les versions de MiniMax H3** (*BF16 / FP8 / INT8 / NVFP4 officiel, Singularity V1 / V2 / V3, FastH3 OmniRef 8-step, merges*), toutes les précisions **Qwen3-VL**, et **aussi bien `CrispVAE` que le `minimax_h3_video_vae` officiel**.
  * Désactive automatiquement le LoRA Turbo 8-step externe si votre modèle est déjà distillé (`FastH3`), et bascule proprement si le TinyVAE `taeh3` n'est pas installé.
* **🔒 H3 Director Deep Lock (`90f / 3.8s` — Zéro Délavage & Zéro Assombrissement sur 60–120+ Segments !)** :
  * Verrouille **90 frames (`3.75s` = `27` tokens vidéo + `150` tokens audio)** en **bit-exact (`MAE = 0.000000`, zéro ré-encodage VAE)** couplé à **`0.04` de micro-bruit d'attention DiT** et à un **fondu cosinus 1.5s** sur le raccord lumineux : contraste, grain de peau et lumière restent 100 % intacts sur **15 à 30 minutes de film (60–120+ plans)**, **y compris sur les clips musicaux `🔒 Lock Audio`** !
* **🎵 Clips Musicaux & Lip-Sync Studio (`🔒 Lock Audio`)** :
  * Importez votre musique avec voix (mono ou stéréo) sur `Audio 0` et activez le cadenas **`🔒`** : MiniMax H3 conserve votre bande-son originale intacte et synchronise les lèvres du chanteur image par image sur des plans de 15s enchaînés.
* **📖 Bible du Film `@Tag` (`@Face` → `<Subject 1>` Natif) & Empreintes Vocales** :
  * Nommez vos planches personnages (`@Body`, `@Face`) dans la Bible. Écrire `@Face` dans un prompt connecte automatiquement les seules images citées et envoie les balises natives `<Subject 1>` / `<Picture X>` à MiniMax !
* **✨ Assistant `+Multi` (Jusqu'à 120 Segments, Images Partagées & Prompts en Série)** :
  * Pré-chargez vos photos dès l'écran vide ou cliquez sur **`✨ +Multi`** pour lier vos images de référence communes en une fois, ajouter jusqu'à **120 segments** (ou **`🎵 Caler sur la piste Audio`** en 1 clic !), puis coller vos prompts préparés un par un (`Ctrl+V` passe automatiquement au segment suivant !).
* **📋 File Séquentielle Intelligente (`1→N`) & Reprise Ciblée (`Take +1`)** :
  * Lancez tous vos plans dans l'ordre via **`📋 1→N`**, ou faites un **clic droit sur un segment → `Queue New Take (Take +1)`** pour régénérer **uniquement** un plan précis avec une nouvelle graine sans toucher au reste du film.
* **💾 Sauvegarde Disque Anti-Plantage & Assemblage FFmpeg Sans Perte (`-c:v copy`)** :
  * Chaque plan terminé s'intègre **en direct un par un** dans `Project Video Combine` et `Save Final Film` pendant le calcul des plans suivants, avec persistance automatique sur disque et export sans perte ultra-rapide (`+faststart`).

### 🛠️ Installation ou Mise à jour en 1 clic
1. Téléchargez et décompressez **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** depuis **[Releases](../../releases/latest)**.
2. Lancez **`Install_Dependencies.bat`** (Windows) ou `python install_dependencies.py` (Linux/macOS) et ciblez votre dossier **`ComfyUI/custom_nodes`** (met automatiquement à jour une installation v1.0 ou v2.0 existante !).
3. **Redémarrez complètement ComfyUI** + rafraîchissez la page (`Ctrl+F5`), puis ouvrez **`MultiTrack_ContinuumEZ_3LoRA_Community.json`**.
4. Consultez **`Guide_MultiTrack_ContinuumEZ_4Langs.html`** (ou la note intégrée au workflow) pour le manuel complet en 4 langues et les liens Hugging Face des modèles de base.

---

## 📜 Version History / Historique des Versions

* **`v2.1` (Current — Minor Feature & Long-Film Update)**: `+Multi` wizard upgraded up to 120 segments with built-in Shared Reference Image import + Empty Timeline Quick-Start Dock; zero cumulative exposure drift over 60–120+ segments (`1.5s` cosine seam LUT decay); lossless FFmpeg `-c:v copy` stream-copy + 12-clip chunked trim + `+faststart` instant export; fixed `Project Video Combine` `NameError`.
* **`v2.0` (Major Architecture Release)**: Introduced `H3 Director Deep Lock (90f / 3.8s)` bit-exact continuity (`MAE = 0.000000`), Universal MiniMax H3 checkpoint/VAE auto-adaptation, removed Spectrum degradation, Smart `1→N` sequential queue, Crash-Safe progressive assembly, and Dark Cinema 4-language UI.
* **`v1.0` (Initial Community Release)**: MultiTrack Studio timeline, `@Tag` Film Bible, 3 optional LoRAs, and 1-click dependency installer.

---

### 🙏 Credits
* Base Timeline Architecture: [ComfyUI-Easy-Media](https://github.com/yolain/ComfyUI-Easy-Media)
* Utilities & VAE: [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes) • [ComfyUI-H3-CrispVAE](https://github.com/dheeai/ComfyUI-H3-CrispVAE)
