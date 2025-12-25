"""
Admin Panel Customization and Theming
Beautifies the Django admin interface with custom styling and enhancements
"""
from django.contrib import admin

# Customize admin site header and branding
admin.site.site_header = "🍕 Pizza Delivery Admin Panel"
admin.site.site_title = "Pizza Delivery | Admin"
admin.site.index_title = "Welcome to Pizza Delivery Management System"

# Custom CSS for enhanced admin appearance
admin_custom_css = """
<style>
    /* Header Styling */
    #header {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
        color: white;
        padding: 20px;
        border-bottom: 3px solid #ff4500;
    }
    
    #header a, #header a:visited, #header h1, #header h1 a, #header h1 a:visited {
        color: white;
    }
    
    #header h1 {
        font-size: 28px;
        font-weight: bold;
        letter-spacing: 1px;
    }
    
    /* Sidebar Styling */
    #changelist {
        background-color: #f8f9fa;
    }
    
    /* Module List Styling */
    .module h2 {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
        color: white;
        padding: 12px;
        border-radius: 5px 5px 0 0;
        font-weight: bold;
    }
    
    .module {
        border: 1px solid #ddd;
        border-radius: 5px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin-bottom: 15px;
    }
    
    .module table {
        width: 100%;
    }
    
    .module table tr td {
        padding: 10px;
        border-bottom: 1px solid #eee;
    }
    
    .module table tr td a {
        color: #ff6b35;
        text-decoration: none;
        font-weight: 500;
        transition: color 0.3s ease;
    }
    
    .module table tr td a:hover {
        color: #ff4500;
        text-decoration: underline;
    }
    
    /* Button Styling */
    .button, input[type="submit"], input[type="button"], .submit-row input {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
        color: white;
        border: none;
        padding: 10px 20px;
        border-radius: 5px;
        cursor: pointer;
        font-weight: bold;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    
    .button:hover, input[type="submit"]:hover, input[type="button"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(255, 107, 53, 0.3);
    }
    
    .button.default, input[type="submit"].default {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
    }
    
    /* Form Styling */
    fieldset {
        border: 1px solid #ddd;
        border-radius: 5px;
        padding: 15px;
        margin-bottom: 20px;
        background: #fafafa;
    }
    
    fieldset h2 {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
        color: white;
        padding: 10px;
        margin: -15px -15px 15px -15px;
        border-radius: 4px 4px 0 0;
    }
    
    /* Input Fields */
    input[type="text"],
    input[type="password"],
    input[type="email"],
    input[type="number"],
    input[type="url"],
    input[type="date"],
    input[type="datetime-local"],
    input[type="time"],
    textarea,
    select {
        border: 1px solid #ddd;
        border-radius: 4px;
        padding: 8px 12px;
        font-size: 14px;
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
    }
    
    input[type="text"]:focus,
    input[type="password"]:focus,
    input[type="email"]:focus,
    input[type="number"]:focus,
    input[type="url"]:focus,
    input[type="date"]:focus,
    input[type="datetime-local"]:focus,
    input[type="time"]:focus,
    textarea:focus,
    select:focus {
        border-color: #ff6b35;
        box-shadow: 0 0 5px rgba(255, 107, 53, 0.3);
        outline: none;
    }
    
    /* Table Styling */
    table {
        border-collapse: collapse;
    }
    
    table thead th {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
        color: white;
        padding: 12px;
        text-align: left;
        font-weight: bold;
    }
    
    table tbody tr {
        border-bottom: 1px solid #eee;
        transition: background-color 0.2s ease;
    }
    
    table tbody tr:hover {
        background-color: #f5f5f5;
    }
    
    table tbody tr td {
        padding: 10px 12px;
    }
    
    /* Search Box */
    #searchbar {
        background: white;
        border: 2px solid #ff6b35;
        border-radius: 5px;
        padding: 8px;
    }
    
    #searchbar input {
        border: none;
        padding: 5px;
    }
    
    /* Actions */
    .submit-row {
        padding: 15px;
        border-top: 1px solid #ddd;
        background: #f8f9fa;
        border-radius: 5px;
    }
    
    /* Links */
    a {
        color: #ff6b35;
        text-decoration: none;
    }
    
    a:hover {
        color: #ff4500;
        text-decoration: underline;
    }
    
    /* Messages */
    .messagelist {
        border-radius: 5px;
        overflow: hidden;
    }
    
    .messagelist li {
        padding: 12px;
    }
    
    .messagelist .success {
        background: #d4edda;
        border-left: 4px solid #28a745;
    }
    
    .messagelist .warning {
        background: #fff3cd;
        border-left: 4px solid #ffc107;
    }
    
    .messagelist .error {
        background: #f8d7da;
        border-left: 4px solid #dc3545;
    }
    
    /* Pagination */
    .pagination {
        text-align: center;
        margin: 20px 0;
    }
    
    .pagination a, .pagination span {
        display: inline-block;
        padding: 8px 12px;
        margin: 0 2px;
        border: 1px solid #ddd;
        border-radius: 4px;
        text-decoration: none;
        color: #ff6b35;
        transition: all 0.3s ease;
    }
    
    .pagination a:hover {
        background: #ff6b35;
        color: white;
    }
    
    .pagination .this-page {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
        color: white;
        border-color: #ff4500;
    }
    
    /* Inline Admin */
    .inline-related {
        border: 1px solid #ddd;
        border-radius: 5px;
        padding: 15px;
        margin-bottom: 15px;
        background: #fafafa;
    }
    
    .inline-related h3 {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
        color: white;
        padding: 10px;
        margin: -15px -15px 15px -15px;
        border-radius: 4px 4px 0 0;
    }
    
    /* Filters */
    #changelist-filter {
        background: white;
        border: 1px solid #ddd;
        border-radius: 5px;
        padding: 15px;
    }
    
    #changelist-filter h2 {
        background: linear-gradient(135deg, #ff6b35 0%, #ff4500 100%);
        color: white;
        padding: 10px;
        margin: -15px -15px 15px -15px;
        border-radius: 4px 4px 0 0;
    }
    
    #changelist-filter li {
        margin: 8px 0;
    }
    
    #changelist-filter a {
        color: #ff6b35;
        text-decoration: none;
    }
    
    #changelist-filter a:hover {
        color: #ff4500;
    }
    
    #changelist-filter .selected a {
        color: #ff4500;
        font-weight: bold;
    }
</style>
"""


class CustomAdminSite(admin.AdminSite):
    """Custom admin site with enhanced styling"""
    
    def each_context(self, request):
        context = super().each_context(request)
        context.update({
            'site_title': 'Pizza Delivery | Admin',
            'site_header': '🍕 Pizza Delivery Admin Panel',
        })
        return context
    
    def index(self, request, extra_context=None):
        """Customize the index/dashboard view"""
        extra_context = extra_context or {}
        extra_context.update({
            'custom_title': 'Pizza Delivery Management System',
        })
        return super().index(request, extra_context)
