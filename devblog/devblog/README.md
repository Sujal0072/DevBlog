# DevBlog - A Modern Blogging Platform for Developers

A full-stack Django blogging platform with a modern coding-vibe theme featuring dark mode, neon accents, and smooth animations.

## Features

### 🔐 Authentication
- User signup with Django's built-in User model
- User login and logout
- Protected routes with `@login_required` decorator
- Automatic redirect to dashboard after login

### 📝 Blog Features (CRUD)
- **Create**: Logged-in users can create new posts
- **Read**: Public users can view all posts and individual post pages
- **Update**: Users can edit their own posts
- **Delete**: Users can delete their own posts
- **Dashboard**: Users can view all their posts in one place

### 🎨 Front-End Features
- Dark theme with neon blue/purple accents
- Glass-style cards with backdrop blur
- Monospace fonts (Fira Code, JetBrains Mono)
- Smooth fade-in animations
- Responsive mobile menu
- Typing animation on landing page hero
- Smooth scrolling

## Installation

1. **Install Django** (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

4. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

5. **Access the application**:
   - Open your browser and go to `http://127.0.0.1:8000/`

## Project Structure

```
devblog/
├── devblog/          # Main project directory
│   ├── settings.py   # Django settings
│   ├── urls.py       # Main URL configuration
│   └── ...
├── blog/             # Blog app
│   ├── models.py     # Post model
│   ├── views.py      # All views (auth + CRUD)
│   ├── urls.py       # Blog URLs
│   ├── forms.py      # User and Post forms
│   └── templates/    # HTML templates
│       └── blog/
│           ├── base.html
│           ├── landing.html
│           ├── signup.html
│           ├── login.html
│           ├── posts.html
│           ├── detail.html
│           ├── dashboard.html
│           ├── create.html
│           └── update.html
├── static/           # Static files
│   ├── css/
│   │   └── style.css # Main stylesheet
│   └── js/
│       └── main.js   # JavaScript for animations
└── manage.py
```

## Pages

- `/` - Landing page with hero section and latest posts
- `/signup/` - User registration
- `/login/` - User login
- `/posts/` - All posts (public)
- `/post/<id>/` - Individual post detail (public)
- `/dashboard/` - User's posts (login required)
- `/post/create/` - Create new post (login required)
- `/post/<id>/update/` - Edit post (login required, author only)
- `/post/<id>/delete/` - Delete post (login required, author only)

## Technologies Used

- **Backend**: Django 4.2+
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite (default)
- **Fonts**: Fira Code, JetBrains Mono

## Customization

### Colors
Edit the CSS variables in `static/css/style.css`:
```css
:root {
    --accent-blue: #00d4ff;
    --accent-purple: #b794f6;
    --accent-pink: #ff6b9d;
    ...
}
```

### Fonts
Change the font family in `static/css/style.css`:
```css
--font-mono: 'Your Font', monospace;
```

## License

This project is open source and available for personal and commercial use.

