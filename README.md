![Hey, I'm Anh Tú. Open to AI Engineer internships in Hanoi: speech first, plus LLMs and vision.](./assets/header.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/t%C3%BA-tr%E1%BA%A7n-63213038a/"><img src="https://img.shields.io/badge/LinkedIn-Tr%E1%BA%A7n%20Anh%20T%C3%BA-22D3EE?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=18181b" alt="LinkedIn" /></a>
  <a href="mailto:tutrananh444@gmail.com"><img src="https://img.shields.io/badge/Email-tutrananh444%40gmail.com-58A6FF?style=for-the-badge&logo=gmail&logoColor=white&labelColor=18181b" alt="Email" /></a>
</p>

<p align="center">
  <a href="https://github.com/AE-AI-HIT16/MeetingMindAI/pulls?q=is%3Apr+is%3Amerged+author%3Aitzzchann"><img src="./assets/highlights.svg" width="100%" alt="GPA 3.54 out of 4.0 in Artificial Intelligence at HaUI. MeetingMindAI: 43 merged pull requests, 234 of 424 commits on develop." /></a>
</p>

<p align="center">
  <img src="./assets/terminal-about.gif" width="100%" alt="Terminal: Trần Anh Tú, seeking a part-time AI Engineer internship, HaUI third year, GPA 3.54, strongest in speaker diarization and ASR. Beside it, pixel art of a desk at night." />
</p>

<p align="center"><img src="./assets/divider.svg" width="100%" alt="" /></p>

## 👋 &nbsp;Hi, I'm Anh Tú

Third-year Artificial Intelligence student at Hanoi University of Industry (HaUI).
I build across speech, LLMs and computer vision; speech is where I've gone
deepest.

* 💼 **Looking for**: a part-time AI Engineer internship in Hanoi, available now.
* 📫 **Reach me**: tutrananh444@gmail.com · [LinkedIn](https://www.linkedin.com/in/t%C3%BA-tr%E1%BA%A7n-63213038a/)

<p align="center">
  <img src="https://media.giphy.com/media/p9zGMYsCSglyMgnJgN/giphy.gif" height="200" alt="A cat typing on a laptop" />
</p>

<p align="center"><img src="./assets/divider.svg" width="100%" alt="" /></p>

## ⭐ &nbsp;Featured project: MeetingMindAI

<p align="center">
  <a href="https://github.com/AE-AI-HIT16/MeetingMindAI"><img src="https://img.shields.io/badge/AE--AI--HIT16-MeetingMindAI-58A6FF?style=for-the-badge&logo=github&logoColor=white&labelColor=18181b" alt="MeetingMindAI repository" /></a>
  <a href="https://github.com/AE-AI-HIT16/MeetingMindAI/pulls?q=is%3Apr+is%3Amerged+author%3Aitzzchann"><img src="https://img.shields.io/github/issues-search?query=repo%3AAE-AI-HIT16%2FMeetingMindAI%20is%3Apr%20is%3Amerged%20author%3Aitzzchann&label=my%20merged%20PRs&style=for-the-badge&labelColor=18181b&color=22D3EE" alt="My merged pull requests in MeetingMindAI" /></a>
</p>

A team system that turns Vietnamese meeting recordings into speaker-labelled
transcripts and meeting documents. The offline pipeline is

```text
Silero VAD → CAM++ speaker embeddings → speaker turns → Qwen3-ASR 1.7B → LLM summary & documents
```

I wrote 234 of the 424 commits on the `develop` branch. **What I was responsible for**, by merged PR:

| Area | My pull requests |
| :--- | :--- |
| 🎙️ **Speech pipeline** | [#35](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/35) Silero VAD offline backend and diarization-first transcription · [#37](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/37) Qwen3-ASR 1.7B experiment, promoted to the default ASR |
| 🗣️ **Speaker diarization** | [#9](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/9) sub-segmentation before embedding extraction · [#10](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/10) spectral + agglomerative clustering in place of the basic clusterer · [#12](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/12) word-level speaker attribution for ASR output · [#20](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/20) / [#21](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/21) VAD fixes for short audio, FFmpeg decoding of compressed formats |
| ⚡ **Realtime** | [#68](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/68) realtime pipeline v2: lower partial-transcript latency, partials reconciled by utterance, clean WebSocket shutdown |
| 🔗 **Backend & integration** | [#7](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/7) API ↔ LLM bridge · [#11](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/11) schema alignment · [#16](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/16) real database in place of the mock · [#17](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/17) meeting CRUD endpoints with E2E tests · [#31](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/31) phase 2 end-to-end integration with async document jobs · [#36](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/36) reproducible local setup, test suite isolated from live services |
| 📄 **LLM & documents** | [#14](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/14) LLM summarize route · [#23](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/23) / [#25](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/25) Markdown / DOCX / PDF export · [#29](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/29) extraction-first document planner to cut LLM calls · [#39](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/39) export presets |
| 🚀 **Deploy & CI/CD** | [#42](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/42) / [#50](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/50) GPU inference on RunPod Serverless · [#63](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/63) frontend talks to the EC2 backend directly instead of the RunPod proxy · [#56](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/56) multi-stage Docker build · [#55](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/55) separate test and build jobs · [#58](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/58) split GPU config, disk cleanup before pull · [#59](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/59) / [#62](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/62) EC2 deploy fixes · [#43](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/43)–[#46](https://github.com/AE-AI-HIT16/MeetingMindAI/pull/46) Vercel deploy through GitHub Actions |

<p align="center"><img src="./assets/divider.svg" width="100%" alt="" /></p>

## 🧩 &nbsp;Other projects

| Project | What it is | Domain |
| :--- | :--- | :--- |
| 📘 [TOEIC Master](https://github.com/itzzchann/Toeic_Chatbot) | A TOEIC tutor chatbot that runs fully offline: Gemma 2 on Ollama, hybrid BM25 + ChromaDB retrieval fused with RRF, on a plain CPU with 8 GB of RAM | LLMs & RAG |
| 🅿️ [ParkVision AI](https://github.com/itzzchann/Team2_Parking_Detection) | YOLOv8 marks each parking space free or taken from live video, served through FastAPI and a Streamlit dashboard | Computer vision |

<p align="center"><img src="./assets/divider.svg" width="100%" alt="" /></p>

## 🧰 &nbsp;Tech stack & inference ecosystem

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,pytorch,fastapi,postgres,docker,linux,git&perline=7&theme=dark" alt="Python, PyTorch, FastAPI, PostgreSQL, Docker, Linux, Git" />
</p>

| Domain | Tools I've used | Used in |
| :--- | :--- | :--- |
| ![Speech & Voice AI](https://img.shields.io/badge/Speech_%26_Voice_AI-58A6FF?style=flat-square) | Speaker diarization, Silero VAD, CAM++ speaker embeddings, spectral / agglomerative clustering, Qwen3-ASR 1.7B, `torchaudio`, `librosa`, FFmpeg, WebSocket streaming | [MeetingMindAI](https://github.com/AE-AI-HIT16/MeetingMindAI) |
| ![LLMs & RAG](https://img.shields.io/badge/LLMs_%26_RAG-22D3EE?style=flat-square) | LangChain, Ollama, Gemma 2, ChromaDB, BM25, RRF hybrid search, `sentence-transformers`, RAGAS evaluation | [TOEIC Master](https://github.com/itzzchann/Toeic_Chatbot) |
| ![Computer Vision](https://img.shields.io/badge/Computer_Vision-A78BFA?style=flat-square) | YOLOv8 (Ultralytics), OpenCV, Pillow | [ParkVision AI](https://github.com/itzzchann/Team2_Parking_Detection) |
| ![GPU Inference](https://img.shields.io/badge/GPU_Inference-FBBF24?style=flat-square) | PyTorch, Hugging Face Transformers, `bfloat16` GPU inference | [MeetingMindAI](https://github.com/AE-AI-HIT16/MeetingMindAI) |
| ![Backend & Apps](https://img.shields.io/badge/Backend_%26_Apps-FB7185?style=flat-square) | FastAPI, Pydantic, SQLModel, PostgreSQL, MinIO / S3, Streamlit, Docker, Linux | [MeetingMindAI](https://github.com/AE-AI-HIT16/MeetingMindAI), [ParkVision AI](https://github.com/itzzchann/Team2_Parking_Detection) |
| ![Deploy & CI/CD](https://img.shields.io/badge/Deploy_%26_CI%2FCD-34D399?style=flat-square) | Docker multi-stage builds, GitHub Actions, AWS EC2, RunPod Serverless (GPU), Vercel | [MeetingMindAI](https://github.com/AE-AI-HIT16/MeetingMindAI) |

<p align="center"><img src="./assets/divider.svg" width="100%" alt="" /></p>

## 📊 &nbsp;GitHub activity

<p align="center">
  <img src="https://github.com/itzzchann/itzzchann/raw/output/snake-card.svg" width="100%" alt="Contribution Activity: a snake eats the last year of contributions" />
</p>

<p align="center">
  <img src="./assets/footer-wave.svg" width="100%" alt="The most important thing in communication is hearing what isn't said. Peter Drucker" />
</p>

<p align="center"><sub>Desk pixel art in the terminal by Kirokaze</sub></p>
