# Cloud-Based Bus Pass Booking System

A comprehensive, scalable bus ticket booking system built with Flask, featuring QR code tickets, dynamic pricing, and a professional admin panel.

## 🚀 Features

### Core Features
- **User Registration & Authentication** - Secure user accounts with session management
- **Route Management** - Browse available bus routes with real-time seat availability
- **Dynamic Pricing** - Smart pricing based on demand and seat occupancy
- **QR Code Tickets** - Digital tickets with QR codes for contactless boarding
- **Booking Management** - Complete booking history and ticket downloads
- **Admin Panel** - Comprehensive admin dashboard for route and booking management

### Security Features
- **Duplicate Booking Prevention** - Prevents users from booking the same route twice
- **Ticket Theft Protection** - Unique ticket IDs and QR codes
- **Price Validation** - Server-side price validation to prevent manipulation
- **Session Security** - Secure session management with proper authentication

### Technical Features
- **Scalable Architecture** - Stateless backend ready for high traffic
- **Responsive Design** - Bootstrap 5 for mobile-friendly interface
- **Real-time Updates** - Live seat availability and booking status
- **Professional UI** - Clean, modern interface with intuitive navigation

## 🛠️ Technology Stack

- **Backend**: Python 3.8+, Flask 3.0
- **Database**: SQLite (easily upgradeable to PostgreSQL/MySQL)
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **QR Codes**: qrcode library with Pillow
- **Security**: Werkzeug password hashing, Flask sessions

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd bus-booking-system
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

### 5. Access the System
- **Main Application**: http://localhost:5000
- **Admin Panel**: Login with admin credentials (see below)

## 👤 Default Admin Account

- **Username**: `admin`
- **Password**: `admin123`
- **Email**: `admin@buspass.com`

⚠️ **Important**: Change the admin password in production!

## 📱 Usage Guide

### For Customers

1. **Register/Login**
   - Create a new account or login with existing credentials
   - Access your personal dashboard

2. **Browse Routes**
   - View available bus routes with real-time seat availability
   - See dynamic pricing based on demand
   - Check departure/arrival times and bus details

3. **Book Tickets**
   - Select your preferred route
   - Fill in passenger details and travel date
   - Confirm booking and receive QR code ticket

4. **Manage Bookings**
   - View booking history
   - Download/print tickets
   - Access QR codes for boarding

### For Administrators

1. **Admin Dashboard**
   - View system statistics and overview
   - Monitor total users, routes, bookings, and revenue

2. **Route Management**
   - Add new bus routes with complete details
   - View all routes with occupancy rates
   - Monitor seat availability and pricing

3. **Booking Management**
   - View all customer bookings
   - Filter and search bookings
   - Export booking data for reports
   - Contact customers if needed

## 🏗️ System Architecture

### Database Schema

#### Users Table
- User authentication and profile information
- Admin role management
- Registration timestamps

#### Routes Table
- Complete route information (origin, destination, timing)
- Seat management (total and available seats)
- Pricing information and bus details

#### Bookings Table
- Booking records with unique ticket IDs
- Passenger information and travel details
- QR code storage and booking status
- Foreign key relationships to users and routes

### Security Measures

1. **Password Security**
   - Werkzeug password hashing
   - Minimum password requirements

2. **Session Management**
   - Secure Flask sessions
   - Proper login/logout handling

3. **Booking Security**
   - Duplicate booking prevention
   - Unique ticket ID generation
   - Server-side price validation

4. **Data Validation**
   - Input sanitization
   - Form validation (client and server-side)
   - SQL injection prevention

## 🎨 UI/UX Features

### Responsive Design
- Mobile-first approach with Bootstrap 5
- Adaptive layouts for all screen sizes
- Touch-friendly interface elements

### Professional Styling
- Modern gradient backgrounds
- Consistent color scheme and typography
- Intuitive navigation with icons
- Hover effects and smooth transitions

### User Experience
- Real-time form validation
- Loading states and feedback messages
- Breadcrumb navigation
- Search and filter functionality

## 🔧 Configuration

### Environment Variables
Create a `.env` file for production settings:
```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///bus_booking.db
FLASK_ENV=production
```

### Database Configuration
The system uses SQLite by default. For production, consider:
- PostgreSQL for better performance
- MySQL for compatibility
- Proper database connection pooling

## 📊 Sample Data

The system comes pre-populated with:
- **6 Sample Routes** covering major cities
- **Admin Account** for immediate access
- **Realistic Pricing** and seat configurations
- **Various Route Types** (express, city, coastal, mountain)

### Sample Routes Include:
1. New York ↔ Boston (Express Route)
2. New York → Philadelphia (City Connect)
3. Philadelphia → Washington DC (Metro Link)
4. New York → Miami (Coastal Express)
5. Denver → Salt Lake City (Mountain Route)

## 🚀 Deployment

### Production Checklist
- [ ] Change default admin password
- [ ] Update secret key
- [ ] Configure production database
- [ ] Set up HTTPS
- [ ] Configure proper logging
- [ ] Set up backup strategy
- [ ] Configure monitoring

### Deployment Options
1. **Traditional Hosting** (VPS, dedicated server)
2. **Cloud Platforms** (AWS, Google Cloud, Azure)
3. **Platform as a Service** (Heroku, DigitalOcean App Platform)
4. **Containerization** (Docker, Kubernetes)

## 🔄 API Endpoints

### Public Endpoints
- `GET /` - Homepage
- `POST /register` - User registration
- `POST /login` - User authentication

### Protected Endpoints
- `GET /dashboard` - User dashboard
- `GET /routes` - Available routes
- `POST /confirm_booking` - Create booking
- `GET /ticket/<ticket_id>` - Ticket details

### Admin Endpoints
- `GET /admin` - Admin dashboard
- `GET /admin/routes` - Route management
- `POST /admin/add_route` - Add new route
- `GET /admin/bookings` - All bookings

## 🧪 Testing

### Manual Testing Checklist
- [ ] User registration and login
- [ ] Route browsing and filtering
- [ ] Booking process end-to-end
- [ ] QR code generation
- [ ] Admin panel functionality
- [ ] Responsive design on mobile
- [ ] Security features (duplicate booking prevention)

### Automated Testing (Future Enhancement)
- Unit tests for core functions
- Integration tests for API endpoints
- End-to-end testing with Selenium
- Performance testing for high load

## 🔮 Future Enhancements

### Phase 1 (Short-term)
- [ ] Email notifications for bookings
- [ ] SMS integration for ticket delivery
- [ ] Payment gateway integration
- [ ] Booking cancellation system
- [ ] Route editing functionality

### Phase 2 (Medium-term)
- [ ] Mobile app (React Native/Flutter)
- [ ] Real-time bus tracking
- [ ] Seat selection interface
- [ ] Multi-language support
- [ ] Advanced analytics dashboard

### Phase 3 (Long-term)
- [ ] AI-powered demand forecasting
- [ ] Dynamic route optimization
- [ ] Integration with external bus operators
- [ ] Loyalty program and rewards
- [ ] Advanced reporting and business intelligence

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Common Issues

**Issue**: Application won't start
**Solution**: Ensure all dependencies are installed and Python version is 3.8+

**Issue**: Database errors
**Solution**: Delete `bus_booking.db` file and restart the application

**Issue**: QR codes not generating
**Solution**: Ensure Pillow library is properly installed

### Getting Help
- Check the issues section for common problems
- Create a new issue with detailed error information
- Include system information and steps to reproduce

## 📞 Contact

- **Project Maintainer**: [Your Name]
- **Email**: [your.email@example.com]
- **GitHub**: [Your GitHub Profile]

---

**Built with ❤️ using Flask and Bootstrap 5**

*This system is designed to be production-ready with proper security measures, scalable architecture, and professional UI/UX design.*