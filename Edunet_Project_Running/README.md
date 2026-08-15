# Smart Career Roadmap Generator

An AI-powered web application that helps professionals create personalized career roadmaps to achieve their career goals. Built with Django, HTML, CSS, and JavaScript.

## Features

- 🤖 **AI-Powered Roadmap Generation** - Advanced AI (OpenAI GPT) creates personalized, detailed career roadmaps
- 🎯 **Comprehensive Career Database** - 15+ careers with detailed information, skills, and resources
- 📊 **Multi-Page Interface** - Beautiful, modern UI with multiple pages
- 🎨 **Beautiful Design** - Modern gradient designs with smooth animations
- 📱 **Responsive** - Works perfectly on desktop, tablet, and mobile devices
- 🚀 **Easy to Use** - Simple step-by-step form to generate your roadmap
- 📈 **Progress Tracking** - Track milestones and tasks in your career journey
- 🔄 **Smart Fallback** - Automatically falls back to database-driven roadmaps if AI is unavailable

## Pages

1. **Home** - Landing page with features and how it works
2. **About** - Learn more about the platform and our mission
3. **Generator** - Multi-step form to generate your career roadmap
4. **Results** - View your personalized career roadmap
5. **Contact** - Get in touch with us

## Technology Stack

- **Backend**: Django 4.2+
- **AI/ML**: OpenAI GPT-3.5/GPT-4 API for intelligent roadmap generation
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Custom CSS with modern design patterns
- **Icons**: Font Awesome 6.4.0
- **Fonts**: Google Fonts (Poppins)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Project-R
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up OpenAI API (Optional but Recommended)**
   
   For AI-powered roadmap generation:
   
   - Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
   - Create a `.env` file in the project root (copy from `.env.example`)
   - Add your API key:
     ```
     OPENAI_API_KEY=your_actual_api_key_here
     ```
   
   **Note:** The application works without an API key, but will use the database-driven roadmap generation instead of AI. For the best personalized results, we recommend setting up the OpenAI API key.
   
   **For detailed AI setup instructions, see [AI_SETUP.md](AI_SETUP.md)**
   
   **Quick Setup:** Set the API key as an environment variable:
   ```bash
   # Windows (PowerShell)
   $env:OPENAI_API_KEY="your_api_key_here"
   
   # macOS/Linux
   export OPENAI_API_KEY="your_api_key_here"
   ```

6. **Run migrations**
   ```bash
   python manage.py migrate
   ```

7. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

9. **Open your browser**
   Navigate to `http://127.0.0.1:8000/`

## Project Structure

```
Project-R/
├── manage.py
├── requirements.txt
├── README.md
├── smartcareer/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── roadmap/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       └── roadmap/
│           ├── base.html
│           ├── home.html
│           ├── about.html
│           ├── generator.html
│           ├── results.html
│           └── contact.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

## Usage

1. **Navigate to the Generator page** from the home page or navigation menu
2. **Fill out the form** with your information:
   - Personal Information (Name, Current Role, Target Role, Experience)
   - Skills & Goals
3. **Submit the form** to generate your personalized roadmap
4. **View your roadmap** on the Results page with detailed phases, tasks, and milestones

## Features in Detail

### Home Page
- Hero section with call-to-action buttons
- Features showcase
- How it works section
- Call-to-action section

### About Page
- Mission statement
- How we help section
- Technology overview
- Statistics
- Company values

### Generator Page
- Multi-step form with validation
- Beautiful UI with step indicators
- Loading state during roadmap generation
- Error handling

### Results Page
- Detailed roadmap display
- Phase-by-phase breakdown
- Tasks and milestones
- Recommended skills
- Resource recommendations
- Print functionality

### Contact Page
- Contact information
- Contact form
- Social media links

## Customization

### Colors
Edit the CSS variables in `static/css/style.css`:
```css
:root {
    --primary-color: #6366f1;
    --secondary-color: #8b5cf6;
    /* ... */
}
```

### AI Configuration
The application uses OpenAI's GPT models for roadmap generation. To configure:

1. **Set API Key**: Add `OPENAI_API_KEY` to your `.env` file or environment variables
2. **Choose Model**: Set `OPENAI_MODEL` to `gpt-3.5-turbo` (default) or `gpt-4` for better quality
3. **Fallback**: If no API key is set, the system automatically uses the comprehensive career database

The AI service is in `roadmap/ai_service.py` and can be customized for different AI providers.

## Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/` to:
- View all roadmap requests
- Manage data
- Monitor usage

## Development

### Running Tests
```bash
python manage.py test
```

### Collecting Static Files (for production)
```bash
python manage.py collectstatic
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Support

For support, email support@smartcareer.com or visit our contact page.

## Acknowledgments

- Font Awesome for icons
- Google Fonts for typography
- Django community for excellent documentation

---

Made with ❤️ for career-driven professionals
