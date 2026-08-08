# 📝 Answer Check Using NLP

A comprehensive web application that uses Natural Language Processing
(NLP) to evaluate and compare student answers against model answers. The
system extracts text from various file formats (PDF, DOCX, images) and
provides detailed analysis including keyword matching, semantic
similarity, and tone analysis.

**🎯 Project Status: COMPLETE & DOCKERIZED** ✅

## ✨ Features

### 🔍 Text Extraction & Processing

-   **Multi-format Support**: PDF, DOCX, DOC, TXT, PNG, JPG, JPEG, GIF,
    BMP
-   **Advanced OCR**: Gemini Vision API for handwritten/scanned
    documents
-   **Hybrid PDF Processing**: Direct text extraction with OCR fallback
    for scanned pages
-   **Intelligent Fallbacks**: Graceful degradation when OCR services
    are unavailable
-   **Text Preprocessing**: Advanced cleaning, tokenization,
    lemmatization, and stop-word removal

### 📊 Comprehensive Evaluation Engine

-   **Keyword Matching**: Advanced algorithm identifying matching
    keywords between answers
-   **Semantic Similarity**: Sentence Transformers for deep meaning
    comparison
-   **Tone Analysis**: Sentiment analysis using TextBlob with multiple
    tone categories
-   **Weighted Scoring**: Configurable evaluation weights (Keywords:
    10%, Semantics: 70%, Tone: 20%)
-   **Real-time Processing**: Instant evaluation results with detailed
    breakdowns

### 🎨 Modern UI/UX

-   **Fully Responsive**: Optimized for desktop, tablet, and mobile
    devices
-   **Loading States**: Animated spinners and progress indicators during
    processing
-   **File Management**: Drag-and-drop upload with file type detection
    and size limits
-   **Progress Visualization**: Dynamic animated progress bars with
    accurate percentage display
-   **Interactive Elements**: Hover effects, smooth transitions, and
    visual feedback
-   **Error Handling**: User-friendly error messages and recovery
    options

### 🔧 Advanced Technical Features

-   **State Persistence**: LocalStorage integration for data
    preservation across sessions
-   **Navigation Control**: Smart routing with automatic redirects and
    user choice
-   **API Architecture**: RESTful FastAPI backend with comprehensive
    error handling
-   **Performance Optimization**: Efficient text processing and memory
    management

## 🛠️ Technology Stack

### Backend

-   **Python 3.13**: Core programming language
-   **FastAPI**: High-performance async web framework
-   **Uvicorn**: ASGI server for production deployment
-   **Sentence Transformers**: Advanced semantic similarity using
    transformer models
-   **TextBlob**: Sentiment analysis and tone detection
-   **NLTK**: Natural language processing toolkit
-   **PyPDF2**: PDF text extraction and manipulation
-   **python-docx**: Microsoft Word document processing
-   **Pillow**: Comprehensive image processing
-   **pdf2image**: PDF to image conversion for OCR processing
-   **Gemini Vision API**: Google AI for advanced OCR capabilities
-   **Transformers**: Hugging Face transformers for NLP models

### Frontend

-   **React 18**: Modern JavaScript library with hooks
-   **Vite**: Lightning-fast build tool and development server
-   **React Router**: Declarative client-side routing
-   **CSS3**: Advanced styling with animations and responsive design
-   **React Icons**: Comprehensive icon library
-   **LocalStorage API**: Client-side data persistence
-   **Responsive Design**: Mobile-first approach with breakpoints

## 📋 Prerequisites

Before running this project, ensure you have the following installed:

### System Requirements

-   **Docker Desktop** with Docker Compose
-   **Git** for version control
-   **8 GB RAM minimum recommended**
-   **Internet connection** for Gemini API calls and the initial image
    build

> Python, Node.js, npm, Poppler, NLTK data, and application dependencies
> are installed inside the Docker images. You do not need to install
> them manually on the host machine.

### API Key Required

-   **Google Gemini API Key**: Required for OCR functionality
    -   Create a key in Google AI Studio.
    -   The key is loaded through the `GEMINI_API_KEY` environment
        variable.
    -   **Never hardcode or commit the API key.**

## 🚀 Installation & Setup

### 1. Clone the Repository

``` bash
git clone https://github.com/Imas7264/Subjective-Handwritten-Answer-Evaluation-using-NLP.git
cd Subjective-Handwritten-Answer-Evaluation-using-NLP
```

### 2. Configure the Gemini API Key

Create a `.env` file in the project root:

``` env
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

The backend reads the key from the environment:

``` python
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
```

The `.env` file is ignored by Git and must not be committed.

### 3. Build the Docker Images

From the project root, run:

``` bash
docker compose build
```

The project builds two services:

-   `backend` --- FastAPI, Poppler, NLTK data, CPU-only PyTorch, and NLP
    dependencies
-   `frontend` --- React and Vite

The backend explicitly uses the CPU-only PyTorch wheel to avoid
unnecessary CUDA/NVIDIA dependencies and reduce image size.

> The first backend build can take several minutes because PyTorch and
> the NLP libraries are large. Docker caches completed layers, so later
> builds are generally faster when dependency files have not changed.

### 4. Start the Application

``` bash
docker compose up -d
```

The services will be available at:

-   **Frontend:** `http://localhost:5173`
-   **Backend API:** `http://localhost:8000`
-   **FastAPI Documentation:** `http://localhost:8000/docs`

Check the running services with:

``` bash
docker compose ps
```

### 5. View Logs

View logs for all services:

``` bash
docker compose logs
```

Follow backend logs in real time:

``` bash
docker compose logs -f backend
```

Follow frontend logs in real time:

``` bash
docker compose logs -f frontend
```

### 6. Stop the Application

``` bash
docker compose down
```

### Rebuilding After Changes

For backend changes:

``` bash
docker compose build backend
docker compose up -d --force-recreate backend
```

For frontend changes:

``` bash
docker compose build frontend
docker compose up -d --force-recreate frontend
```

## 🎯 Usage Guide

### Step 1: Upload Files

1.  Navigate to the home page (`http://localhost:5173`)
2.  **Upload Model Answer**: Select the official answer key file
3.  **Upload Student Answer**: Select the student's submitted answer
4.  Supported formats: PDF, DOCX, DOC, TXT, PNG, JPG, JPEG, GIF, BMP

### Step 2: Process Files

1.  Click **"Process & Review Extracted Text"**
2.  Wait for the loading indicator to complete text extraction
3.  The system will automatically navigate to the results page

### Step 3: Review Results

1.  **Extracted Text**: View the processed text from both files
2.  **Evaluation Metrics**:
    -   **Keywords**: Percentage of matching keywords (0-100%)
    -   **Semantics**: Semantic similarity score (0-100%)
    -   **Tone**: Sentiment analysis result
    -   **Word Count**: Comparison of answer lengths
3.  **Overall Score**: Weighted combination of all metrics

### Step 4: Additional Actions

-   **📤 Upload New Files**: Clear current data and upload new files
-   **🔄 Start Fresh**: Reset everything and return to upload page

## 🔧 Configuration

### Environment Variables

  Variable              Service    Purpose
  --------------------- ---------- -------------------------------------
  `GEMINI_API_KEY`      Backend    Authenticates Gemini OCR requests
  `VITE_API_BASE_URL`   Frontend   Configures the backend API base URL

Docker Compose currently exposes the backend on host port `8000` and
configures the frontend API URL as `http://127.0.0.1:8000`.

The backend uses the stable Gemini model endpoint for
`gemini-2.5-flash`.

### Evaluation Weights

Modify the scoring formula in
`frontend/src/componants/Evaluation/Evaluation.jsx`:

``` javascript
const testScore = 0.1 * evaluation.keyword + 0.7 * evaluation.semantics + 0.2 * evaluation.toneScore
```

### API Endpoints

-   `GET /`: API status and information
-   `POST /extractFileText`: Extract text from uploaded files
-   `POST /evaluation`: Evaluate answer similarity
-   `GET /docs`: Interactive API documentation

### File Size Limits

-   Maximum file size: Configurable in upload components
-   Recommended: Keep files under 10MB for optimal performance

## 🐛 Troubleshooting

### Docker Build Is Slow

-   **Issue**: The backend image takes time to build.
-   **Cause**: PyTorch and NLP dependencies are large.
-   **Solution**: Allow the first build to finish and avoid `--no-cache`
    unless necessary. Later builds can reuse Docker's cached layers.

### Backend Does Not Start

Check the backend logs:

``` bash
docker compose logs backend --tail=100
```

Verify that the backend container is running:

``` bash
docker compose ps
```

### OCR Returns an API Error

-   Confirm that `.env` exists in the project root.
-   Confirm that `GEMINI_API_KEY` contains a valid key.
-   Do not add quotes around the key unless they are intentionally part
    of the value.
-   If a key is exposed publicly, revoke it and create a new one.

### PDF OCR or Conversion Fails

Poppler is installed inside the backend Docker image. Rebuild the
backend if the Dockerfile or system dependencies were changed:

``` bash
docker compose build backend
docker compose up -d --force-recreate backend
```

### Frontend Cannot Reach the Backend

Confirm that both containers are running and ports `5173` and `8000` are
published:

``` bash
docker compose ps
```

The browser must use the published host backend address, not the
internal Docker service hostname.

### Evaluation Shows 0 Keywords

Check that text extraction completed successfully and inspect the
backend logs for extraction errors.

### Docker Disk Usage

Inspect Docker storage:

``` bash
docker system df
```

Remove unused build cache when necessary:

``` bash
docker builder prune
```

## 📁 Project Structure

``` text
Answer-check-using-NLP/
├── backend/
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── app.py
│   ├── evaluation.py
│   ├── requirements.txt
│   └── text_preprocessing.py
├── frontend/
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── public/
│   │   └── images/
│   ├── src/
│   │   ├── componants/
│   │   ├── pages/
│   │   ├── StateManager/
│   │   ├── images/
│   │   ├── api.js
│   │   └── main.jsx
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
├── Test Files/
├── .env                  # Local only; ignored by Git
├── .gitignore
├── docker-compose.yaml
└── README.md
```

## 🤝 Contributing

1.  Fork the repository
2.  Create a feature branch (`git checkout -b feature/amazing-feature`)
3.  Commit your changes (`git commit -m 'Add amazing feature'`)
4.  Push to the branch (`git push origin feature/amazing-feature`)
5.  Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file
for details.

## 🙏 Acknowledgments

-   **Gemini API** by Google for OCR capabilities
-   **Sentence Transformers** for semantic similarity
-   **FastAPI** for the robust backend framework
-   **React** for the modern frontend library

## 📞 Support

For support, please check the troubleshooting section above or open an
issue in the repository.

------------------------------------------------------------------------

## 🎯 Quick Start Guide

``` bash
git clone https://github.com/Imas7264/Subjective-Handwritten-Answer-Evaluation-using-NLP.git
cd Subjective-Handwritten-Answer-Evaluation-using-NLP
```

Create `.env` in the project root:

``` env
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

Then run:

``` bash
docker compose build
docker compose up -d
```

Open `http://localhost:5173` and start evaluating answers.

### Project Status: ✅ COMPLETE & DOCKERIZED

-   **Core Features**: Implemented and tested
-   **OCR**: Gemini-based handwritten and scanned-document extraction
-   **Evaluation**: Keyword, semantic, and tone analysis
-   **Docker**: Separate frontend and backend images managed with Docker
    Compose
-   **Backend Optimization**: CPU-only PyTorch installation
-   **API Key Handling**: Environment-based configuration
-   **Documentation**: Docker-first setup and troubleshooting guide

**Happy Evaluating! 🎓📚✨**
