# NutriNova - AI-Powered Nutrition Tracking App

An intelligent nutrition tracking application that uses AI to analyze food images, provide personalized dietary advice, and track daily calorie intake with health chatbot support.

## 🚀 Features

- **📸 AI Food Recognition**: Upload food images for instant nutritional analysis
- **💬 Health Chatbot**: Get personalized nutrition advice from AI
- **📊 Calorie Tracking**: Monitor daily calorie intake with progress tracking
- **👤 User Profiles**: Personalized recommendations based on health metrics
- **🗂️ Food History**: Track and analyze your eating patterns
- **☁️ Cloud Database**: Secure MySQL database via Clever Cloud

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Database**: MySQL (Clever Cloud)
- **AI/ML**: 
  - Food Recognition (Hugging Face Transformers)
  - Gemini API for dietary advice
  - RAG System for health chatbot
- **Frontend**: HTML/CSS/JavaScript
- **Deployment**: Render.com

## 📦 Installation

### Prerequisites
- Python 3.11+
- MySQL database (Clever Cloud recommended)

### Local Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/Mohitkoli987/nutrinova.git
   cd nutrinova
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your MySQL credentials
   ```

4. **Configure MySQL password**
   ```bash
   python setup_mysql.py
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

The app will be available at `http://localhost:9990`

## 🌐 Deployment (Render.com)

### Quick Deploy
1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Ready for Render deployment"
   git push origin main
   ```

2. **Deploy on Render**
   - Go to [Render.com](https://render.com)
   - Connect your GitHub repository
   - Render will automatically detect the `render.yaml` configuration
   - Set your MySQL password as an environment variable: `MYSQL_PASSWORD`

### Manual Configuration
If auto-detection fails, create a **Web Service** with:
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python app.py`
- **Environment Variables**:
  ```
  MYSQL_HOST=bpgvazf65ciwy0ujyqle-mysql.services.clever-cloud.com
  MYSQL_USER=uakamy2ijuhbcbmi
  MYSQL_PASSWORD=your_password_here
  MYSQL_DATABASE=bpgvazf65ciwy0ujyqle
  MYSQL_PORT=3306
  ```

## 🔧 Configuration

### Database Setup
The app uses MySQL on Clever Cloud. Update your credentials in:
- `.env` file (for local development)
- Render environment variables (for production)

### API Keys
The app includes backup API keys for:
- USDA FoodData Central
- Gemini AI

You can use the built-in keys or add your own in the environment variables.

## 📱 Usage

1. **Create Account**: Sign up with username, email, and password
2. **Complete Profile**: Add your health metrics for personalized recommendations
3. **Analyze Food**: Upload food images or use the chatbot
4. **Track Calories**: Monitor daily intake with the calorie tracker
5. **Get Advice**: Chat with the AI health assistant

## 🏗️ Project Structure

```
nutrinova/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── render.yaml           # Render deployment config
├── setup_mysql.py        # MySQL setup script
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore file
├── templates/            # HTML templates
├── nutrition_knowledge/  # RAG knowledge base
├── rag_cache/           # RAG cache directory
└── README.md            # This file
```

## 🔍 API Endpoints

- `GET /` - Home page
- `POST /register` - User registration
- `POST /login` - User login
- `POST /logout` - User logout
- `GET /profile` - Get user profile
- `POST /profile` - Update user profile
- `POST /recognize` - Analyze food image
- `GET /history` - Get food analysis history
- `DELETE /history/<id>` - Delete history item
- `GET /calorie-today` - Get today's calorie data
- `POST /log-food` - Log food manually
- `POST /chat` - Health chatbot
- `POST /reload-knowledge` - Reload RAG knowledge base

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues:
1. Check the [Issues](https://github.com/Mohitkoli987/nutrinova/issues) page
2. Create a new issue with detailed information
3. Include error messages and steps to reproduce

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=Mohitkoli987/nutrinova&type=Date)](https://star-history.com/#Mohitkoli987/nutrinova&Date)

---

**Made with ❤️ for health-conscious individuals**
