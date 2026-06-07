# 🤖 Multimodal UI/UX Audit Engine 🎨

An automated, asynchronous Python pipeline that launches a headless browser, captures multi-fold screen layouts, and leverages **Google Gemini 2.5 Flash** to generate structured, professional design engineering audits.

---

## ⚡ Key Features

- **Browser Automation:** Simulates user scrolling profiles using `Playwright`'s async browser engine.
- **Session Persistence:** Handles `state.json` contexts to securely bypass login walls via cached auth states.
- **Multimodal Payloads:** Packs raw image bytes dynamically into standard structure layouts (`types.Part.from_bytes`) for model evaluation.
- **Console Visualization:** Leverages `Rich` markdown rendering to print a beautifully formatted, terminal-friendly audit report.

---

## 🏗️ Core Architecture & Pipeline

```text
[Target URL] ➡️ [Playwright Async Viewport Capture] ➡️ [Dynamic Folds Scroll Layout]
                                                                    ⬇️
[Rich Terminal Report] ⬅️ [Gemini 2.5 Flash Analysis] ⬅️ [Structured Binary Part Arrays]
```

---

## 🛠️ Local Environment Setup

### 1. Clone & Navigate

```bash
git clone https://github.com
cd gemini-ui-auditor
```

### 2. Configure Virtual Environment & Packages

```bash
python3 -m venv venv
source venv/bin/activate
pip install google-genai playwright rich python-dotenv
```

### 3. Install Playwright Core System Binaries

```bash
playwright install chromium
```

### 4. Inject Environment Secret

Create a `.env` configuration file in the project root:

```text
GEMINI_API_KEY=your_actual_google_gemini_api_key_here
```

---

## 🚀 Execution

Fire up the asynchronous monitoring process from your terminal:

```bash
python main.py
```

---

## 🕵️‍♂️ Audit Report Schema

The pipeline instructs the model payload to isolate, categorize, and report visual interface flows based on four pillars:

| Category             | Metric Scope                                                        |
| :------------------- | :------------------------------------------------------------------ |
| **Visual Identity**  | Layout balance, grid consistency, and element alignment.            |
| **Typography**       | Font parings, readable text contrast levels, and element hierarchy. |
| **UX Friction**      | Clear Call-to-Actions (CTAs) and structural visual noise.           |
| **Actionable Fixes** | Bulleted prioritization of top 3 critical design adjustments.       |

---

_Developed as a showcase for LinkedIn portfolios in automated AI workflows._
