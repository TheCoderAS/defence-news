# Security Documentation

## 🔒 Security Status

This document outlines the security measures implemented in the World Defence News website and provides recommendations for maintaining security.

## ✅ Implemented Security Features

### 1. Django Security Settings

#### ✅ CSRF Protection
- CSRF middleware enabled
- CSRF tokens on all forms
- Secure cookies in production

#### ✅ XSS Protection
- Django's automatic template escaping
- Content Security Policy headers
- X-XSS-Protection header

#### ✅ SQL Injection Protection
- Django ORM (parameterized queries)
- No raw SQL queries
- Input validation and sanitization

#### ✅ Clickjacking Protection
- X-Frame-Options: DENY
- Frame-ancestors CSP directive

### 2. Authentication & Authorization

#### ✅ Password Security
- Strong password validators enabled
- Password hashing (PBKDF2)
- Password reset timeout (1 hour)

#### ✅ Session Security
- Secure session cookies in production
- HttpOnly cookies
- SameSite cookie attribute
- Session timeout

### 3. HTTPS & SSL

#### ✅ SSL/TLS Configuration
- HTTPS redirect in production
- HSTS (HTTP Strict Transport Security)
- Secure cookie flags
- SSL certificate validation

### 4. Security Headers

All responses include:
- ✅ Content-Security-Policy
- ✅ X-Content-Type-Options: nosniff
- ✅ X-Frame-Options: DENY
- ✅ X-XSS-Protection: 1; mode=block
- ✅ Referrer-Policy: strict-origin-when-cross-origin
- ✅ Permissions-Policy

### 5. Input Validation

#### ✅ User Input Sanitization
- Query length limits (200 chars)
- HTML escaping in templates
- Django's built-in escaping
- URL validation

### 6. Rate Limiting

#### ✅ Protection Against Brute Force
- Rate limiting middleware (100 requests/minute per IP)
- Can be enabled/disabled via settings
- Configurable thresholds

### 7. CORS Configuration

#### ✅ Cross-Origin Resource Sharing
- Whitelist-based CORS
- Credentials protection
- Preflight caching

### 8. Admin Security

#### ✅ Django Admin Protection
- Strong authentication required
- CSRF protection
- Permission-based access
- Admin URL customization recommended

## ⚠️ Security Recommendations

### Critical (Must Do Before Production)

1. **Change SECRET_KEY**
   ```bash
   python manage.py shell -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```
   Set in environment variable: `SECRET_KEY`

2. **Set DEBUG=False**
   ```env
   DEBUG=False
   ```

3. **Configure ALLOWED_HOSTS**
   ```env
   ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
   ```

4. **Use Strong Database Passwords**
   - Minimum 16 characters
   - Mix of uppercase, lowercase, numbers, symbols

5. **Enable Rate Limiting**
   - Uncomment `RateLimitMiddleware` in settings.py
   - Adjust limits as needed

### Important (Should Do)

1. **Customize Admin URL**
   ```python
   # In urls.py, change:
   path('admin/', admin.site.urls),
   # To:
   path('your-secret-admin-path/', admin.site.urls),
   ```

2. **Set Up Firewall**
   - Only allow ports 80, 443, 22 (SSH)
   - Block all other ports

3. **Regular Security Updates**
   ```bash
   pip list --outdated
   pip install --upgrade django
   ```

4. **Database Backups**
   - Daily automated backups
   - Off-site backup storage
   - Test restore procedures

5. **Monitor Logs**
   - Review Django logs regularly
   - Set up log monitoring/alerts
   - Monitor failed login attempts

6. **Use Environment Variables**
   - Never commit secrets to git
   - Use .env file (add to .gitignore)
   - Use secrets management in production

### Recommended (Best Practices)

1. **Two-Factor Authentication**
   - Enable 2FA for admin users
   - Use django-otp or similar

2. **Security Headers**
   - Already implemented via middleware
   - Verify with securityheaders.com

3. **Regular Security Audits**
   - Run `python manage.py check --deploy`
   - Use tools like `safety` to check dependencies
   - Regular penetration testing

4. **Dependency Management**
   ```bash
   pip install safety
   safety check
   ```

5. **File Upload Security**
   - Validate file types
   - Scan for malware
   - Store outside web root
   - Limit file sizes

6. **API Security**
   - Rate limiting on API endpoints
   - Authentication required
   - Input validation
   - Output sanitization

## 🛡️ Security Checklist

### Pre-Deployment Checklist

- [ ] SECRET_KEY changed from default
- [ ] DEBUG=False
- [ ] ALLOWED_HOSTS configured
- [ ] Strong database passwords
- [ ] HTTPS/SSL configured
- [ ] Security headers verified
- [ ] Rate limiting enabled
- [ ] Admin URL customized
- [ ] Environment variables set
- [ ] Database backups configured
- [ ] Logging configured
- [ ] Firewall rules set
- [ ] Dependencies updated
- [ ] Security audit completed

### Ongoing Security

- [ ] Regular dependency updates
- [ ] Monitor security advisories
- [ ] Review access logs weekly
- [ ] Test backups monthly
- [ ] Security patches applied promptly
- [ ] Review user permissions quarterly

## 🔍 Security Testing

### Tools for Security Testing

1. **Django Security Check**
   ```bash
   python manage.py check --deploy
   ```

2. **Dependency Security**
   ```bash
   pip install safety
   safety check
   ```

3. **SSL Testing**
   - https://www.ssllabs.com/ssltest/

4. **Security Headers**
   - https://securityheaders.com/

5. **Penetration Testing**
   - OWASP ZAP
   - Burp Suite
   - Nikto

## 🚨 Common Vulnerabilities to Watch

1. **SQL Injection**
   - ✅ Protected by Django ORM
   - ⚠️ Never use raw SQL with user input

2. **XSS (Cross-Site Scripting)**
   - ✅ Protected by template escaping
   - ⚠️ Never use `|safe` filter with user input

3. **CSRF (Cross-Site Request Forgery)**
   - ✅ Protected by CSRF middleware
   - ⚠️ Always use `{% csrf_token %}` in forms

4. **Clickjacking**
   - ✅ Protected by X-Frame-Options
   - ✅ Protected by CSP frame-ancestors

5. **Session Hijacking**
   - ✅ Protected by secure cookies
   - ✅ Protected by HttpOnly flag

6. **Brute Force Attacks**
   - ✅ Protected by rate limiting
   - ⚠️ Monitor failed login attempts

## 📞 Security Incident Response

If you suspect a security breach:

1. **Immediate Actions**
   - Change all passwords
   - Rotate SECRET_KEY
   - Review access logs
   - Check for unauthorized changes

2. **Investigation**
   - Identify attack vector
   - Assess damage
   - Document findings

3. **Remediation**
   - Patch vulnerabilities
   - Restore from backups if needed
   - Update security measures

4. **Prevention**
   - Implement additional safeguards
   - Update security policies
   - Train team members

## 📚 Additional Resources

- [Django Security](https://docs.djangoproject.com/en/stable/topics/security/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Django Security Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)
- [Security Headers](https://securityheaders.com/)

## ⚖️ Disclaimer

No system is 100% secure. This document provides best practices and recommendations, but security is an ongoing process. Regular updates, monitoring, and vigilance are essential for maintaining security.

