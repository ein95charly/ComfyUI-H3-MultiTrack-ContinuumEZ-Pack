# 🎬 ComfyUI H3 MultiTrack Studio • H3 Director Edition (v2.0 Community Pack)

**🇬🇧 English** | **🇫🇷 Français** *(Studio UI, Tooltips & Workflow Notes natively switch live between **EN | FR | 中文 | ES**)*

---

## 🎥 Full Video Tutorial & Demo (Click to Watch on YouTube)

<div align="center">
  <a href="https://www.youtube.com/watch?v=1TDoq3iW6z4" target="_blank">
    <img src="https://img.youtube.com/vi/1TDoq3iW6z4/maxresdefault.jpg" alt="Create Full AI Music Videos & Films in ComfyUI | MiniMax H3 MultiTrack + H3 Director v2.0 Workflow" width="860" />
  </a>
  <br />
  <a href="https://www.youtube.com/watch?v=1TDoq3iW6z4" target="_blank">
    <img src="https://img.shields.io/badge/%E2%96%B6%EF%B8%8F_Watch_Full_12--Min_Tutorial_%26_1m45s_Demo_on_YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch on YouTube" />
  </a>
</div>

---

## 📦 Download & Security Scan / Téléchargement & Antivirus

* **📥 Direct Download (`.zip` Pack)**: Go to **[Releases](../../releases/latest)** on the right and download **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`**.
* **🎬 YouTube Video Guide**: **[Create Full AI Music Videos & Films in ComfyUI | MiniMax H3 MultiTrack + H3 Director v2.0](https://www.youtube.com/watch?v=1TDoq3iW6z4)** *(Complete step-by-step setup, `@Tag` character sheets, `🔒` vocal lip-sync, and continuous `1m45s` 7-shot zero-washout showcase!)*
* **🛡️ VirusTotal Scan (0 Detections — 100% Clean & Open-Source):  
  👉 https://www.virustotal.com/gui/file/af44eb9719a1b4180c331991ba182d0ac2751f46dfcacaa5abb4934598d039bd?nocache=1 
  *(Both `Install_Dependencies.bat` and `install_dependencies.py` are plain-text scripts you can inspect directly in any text editor or right here on GitHub.)*
* **☕ Support the Project (Optional Donation / Soutenir le partage)** :  
  If this workflow saves you hours of work and you'd like to buy me a coffee / Si ce workflow vous aide et que vous souhaitez soutenir mon travail :  
  👉 PayPal : https://www.paypal.com/paypalme/ein95charly ❤️

---

## 🇬🇧 English Overview

A complete, lightweight, studio-grade **MiniMax H3** filmmaking & music-video suite for **ComfyUI** — combining a dark-themed **MultiTrack NLE Timeline**, **H3 Director (`39f` Drift-Control AV)** zero-washout long-form continuity, **Universal H3 Model Auto-Adaptation**, **Smart `@Tag` Film Bible**, and **Crash-Safe Live Shot Assembly**.

### ✨ Key Features (v2.0)
* **🌍 Universal MiniMax H3 Compatibility (Zero Rewiring)**:
  * Works out of the box with **any MiniMax H3 checkpoint worldwide** (*Official BF16 / FP8 / INT8 / NVFP4, Singularity V1 / V2 / V3, FastH3 OmniRef 8-step, custom merges*) and **any Qwen3-VL precision**.
  * One universal Video VAE loader natively supports **both `CrispVAE` (INT8/BF16) and the official `minimax_h3_video_vae`**.
  * Automatically skips the external 8-step Turbo LoRA if your chosen checkpoint is already pre-distilled (e.g. `FastH3`), and gracefully falls back if `taeh3` TinyVAE is not installed.
* **🔗 H3 Director Continuity (`39f` Drift-Control AV & `22f` Anchor — Zero Washout!)**:
  * Passes raw 39-frame latent motion & audio context directly from shot to shot with **zero VAE re-encoding** and **100% pure unapproximated H3 sampling** — keeping contrast, skin texture, and studio lighting rock-solid past `45s`, `90s`, and `2m+`!
* **🎵 Music Video Vocal Lock (`🔒 Lock Audio`) & 48kHz Cinema Master**:
  * Drop any song with vocals (mono or stereo) onto an audio track and click **`🔒 Lock Audio`**: MiniMax H3 preserves your original studio music 100% untouched and lip-syncs your singer frame-by-frame across unlimited 15s segments.
* **📖 Smart `@Tag` Film Bible & Voice Prints (`@Face` → Native `<Subject 1>`)**:
  * Tag character sheets (`@Body`, `@Face`) and optional 15s voice prints (`@Voice_Hero`) once. Typing `@Face` in any shot prompt automatically wires **only** cited reference images for that shot and translates them into MiniMax's native `<Subject 1>` / `<Picture X>` tokens!
* **📋 Smart Sequential Multi-Shot Queue (`1→N`) & Surgical Retakes (`Take +1`)**:
  * Click **`📋 1→N`** to queue your entire timeline sequentially (each shot automatically waits for the previous shot's H3 Director latent context), or **right-click any segment → `Queue New Take (Take +1)`** to re-roll **only** that single shot with a fresh seed without touching the rest of your film!
* **💾 Crash-Safe Disk Persistence & `<1s` Seamless `Project Video Combine`**:
  * Every finished shot integrates **live one-by-one** into `Project Video Combine` and `Save Final Film` while remaining shots render.
  * All generated takes persist automatically on disk — even after a ComfyUI restart or crash — with `<1s` FFmpeg **`▶ Combine`** (works even while the GPU is busy!) and **seamless single-stream playback** across shot boundaries.
* **🎨 3 Optional LoRA Slots (`Ctrl+B`), 3D Latent Upscaler & Live 4-Language UI**:
  * Toggle up to 3 community style/action LoRAs with `Ctrl+B`, enable optional `1.5×` 3D-Conv Latent Upscaling, and switch the dark cinema UI + canvas notes live between **English, Français, 中文, and Español**.

### 🛠️ 1-Click Installation (Fresh Install & Updates)
1. Download and unzip **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** from **[Releases](../../releases/latest)**.
2. Run **`Install_Dependencies.bat`** (Windows) or `python install_dependencies.py` (Linux/macOS).
3. Select your **`ComfyUI/custom_nodes`** folder when prompted — the installer automatically installs/updates:
   * `ComfyUI-H3-MultiTrack-ContinuumEZ` *(included — MultiTrack Dark Studio + H3 Director Engine + Universal H3 Adapter + Sol-Attn H3)*
   * [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes)
   * [ComfyUI-H3-CrispVAE](https://github.com/dheeai/ComfyUI-H3-CrispVAE)
   * Required Python packages + copies **`MultiTrack_ContinuumEZ_3LoRA_Community.json`** into `ComfyUI/user/default/workflows/`.
4. **Restart ComfyUI completely** and refresh your browser (`Ctrl+F5`), then open **`MultiTrack_ContinuumEZ_3LoRA_Community.json`**.
5. Open **`Guide_MultiTrack_ContinuumEZ_4Langs.html`** (or check the built-in workflow Note) for optional base model Hugging Face links!

---

## 🇫🇷 Présentation en Français

Une suite complète, moderne et légère de réalisation vidéo et de **clips musicaux MiniMax H3** pour **ComfyUI** : **Timeline MultiTrack thème sombre**, continuité longue durée **H3 Director (`39f` sans délavage)**, **Compatibilité H3 Universelle**, **Bible du Film `@Tag`**, et **Assemblage Live Anti-Plantage**.

### ✨ Nouveautés & Points Forts (v2.0)
* **🌍 Compatibilité MiniMax H3 Universelle (Zéro Recâblage)** :
  * Fonctionne immédiatement avec **toutes les versions de MiniMax H3** (*BF16 / FP8 / INT8 / NVFP4 officiel, Singularity V1 / V2 / V3, FastH3 OmniRef 8-step, merges*) et toutes les précisions **Qwen3-VL**.
  * Un seul nœud Video VAE universel charge **aussi bien `CrispVAE` que le `minimax_h3_video_vae` officiel**.
  * Désactive automatiquement le LoRA Turbo 8-step externe si votre modèle est déjà distillé (`FastH3`), et bascule proprement si le TinyVAE `taeh3` n'est pas installé.
* **🔗 Continuité H3 Director (`39f` Drift-Control AV — Zéro Délavage !)** :
  * Transmet directement 39 frames de mouvement et d'audio latents bruts d'un plan à l'autre **sans ré-encodage VAE** et sans approximation dégradante — contraste, grain de peau et éclairage restent intacts au-delà de `45s`, `1m30s` et plus !
* **🎵 Clips Musicaux & Lip-Sync Studio (`🔒 Lock Audio`)** :
  * Importez votre musique avec voix (mono ou stéréo) sur `Audio 0` et activez le cadenas **`🔒`** : MiniMax H3 conserve votre bande-son originale intacte et synchronise les lèvres du chanteur image par image sur des plans de 15s enchaînés.
* **📖 Bible du Film `@Tag` (`@Face` → `<Subject 1>` Natif) & Empreintes Vocales** :
  * Nommez vos planches personnages (`@Body`, `@Face`) dans la Bible. Écrire `@Face` dans un prompt connecte automatiquement les seules images citées et envoie les balises natives `<Subject 1>` / `<Picture X>` à MiniMax !
* **📋 File Séquentielle Intelligente (`1→N`) & Reprise Ciblée (`Take +1`)** :
  * Lancez tous vos plans dans l'ordre via **`📋 1→N`**, ou faites un **clic droit sur un segment → `Queue New Take (Take +1)`** pour régénérer **uniquement** un plan précis avec une nouvelle graine sans toucher au reste du film.
* **💾 Sauvegarde Disque Anti-Plantage & Assemblage FFmpeg `<1s`** :
  * Chaque plan terminé s'intègre **en direct un par un** dans `Project Video Combine` et `Save Final Film` pendant le calcul des plans suivants.
  * Persistance automatique sur disque (aucune vidéo perdue même après un crash ou redémarrage de ComfyUI), assemblage **`▶ Combine`** en moins d'1 seconde même pendant que le GPU travaille, et lecture fluide sans coupure entre les segments.

### 🛠️ Installation ou Mise à jour en 1 clic
1. Téléchargez et décompressez **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** depuis **[Releases](../../releases/latest)**.
2. Lancez **`Install_Dependencies.bat`** (Windows) ou `python install_dependencies.py` (Linux/macOS) et ciblez votre dossier **`ComfyUI/custom_nodes`** (met aussi à jour automatiquement une installation v1.0 existante !).
3. **Redémarrez complètement ComfyUI** + rafraîchissez la page (`Ctrl+F5`), puis ouvrez **`MultiTrack_ContinuumEZ_3LoRA_Community.json`**.
4. Consultez **`Guide_MultiTrack_ContinuumEZ_4Langs.html`** (ou la note intégrée au workflow) pour le manuel complet en 4 langues et les liens Hugging Face des modèles de base.

---

### 🙏 Credits
* Base Timeline Architecture: [ComfyUI-Easy-Media](https://github.com/yolain/ComfyUI-Easy-Media)
* Utilities & VAE: [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes) • [ComfyUI-H3-CrispVAE](https://github.com/dheeai/ComfyUI-H3-CrispVAE)
* The test video was provided to me by a member of the Comfyui community who will release his clip on his networks. She doesn't belong to me.
