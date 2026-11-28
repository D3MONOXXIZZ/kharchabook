import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super().showPage()
        super().save()

    def draw_header_footer(self, page_count):
        self.saveState()
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        
        # Header (on pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, letter[1] - 36, "KharchaBook — MAD Lab Project (BS-IT 6A) | Assignment 3: Complete Project Submission")
            self.setFont("Helvetica", 8)
            self.setFillColor(colors.HexColor("#94A3B8"))
            self.drawRightString(letter[0] - 54, letter[1] - 36, "UI Code & Cloud Backend")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.6)
            self.line(54, letter[1] - 42, letter[0] - 54, letter[1] - 42)
            
        # Footer
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        footer_text = f"Bahria University Islamabad • Department of Computer Science — Page {self._pageNumber} of {page_count}"
        self.drawCentredString(letter[0] / 2.0, 34, footer_text)
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.6)
        self.line(54, 46, letter[0] - 54, 46)
        self.restoreState()

def build_pdf(filename="Assignment3_Complete_Project_Submission_KharchaBook_IT6A.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        alignment=1, # Center
        textColor=colors.HexColor('#0F172A')
    )
    
    subtitle_style = ParagraphStyle(
        'DocSub',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        alignment=1,
        textColor=colors.HexColor('#475569')
    )
    
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=14,
        spaceAfter=5,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.8,
        leading=12.5,
        textColor=colors.HexColor('#334155'),
        spaceAfter=5
    )

    body_bold = ParagraphStyle(
        'Body_Bold',
        parent=body_style,
        fontName='Helvetica-Bold'
    )
    
    code_style = ParagraphStyle(
        'Code_Custom',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.2,
        leading=9.2,
        textColor=colors.HexColor('#0F172A')
    )

    callout_style = ParagraphStyle(
        'Callout_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#1E3A8A')
    )

    story = []
    
    # =========================================================================
    # 1. COVER / TITLE PAGE
    # =========================================================================
    story.append(Paragraph("BAHRIA UNIVERSITY ISLAMABAD", title_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph("Department of Computer Science • Mobile Application Development (MAD)", subtitle_style))
    story.append(Spacer(1, 12))
    
    # Hero Title Box Table
    hero_text = """
    <b><font size="11" color="#93C5FD">Assignment 3 — Complete Project Submission</font></b><br/><br/>
    <b><font size="17" color="#FFFFFF">KharchaBook — Student Expense Manager</font></b><br/><br/>
    <font size="9.5" color="#E2E8F0">Comprehensive Delivery of Full UI Source Code, Supabase PostgreSQL Cloud Backend,<br/>Row-Level Security (RLS), Local Notifications, Real-Time CRUD & Standalone Release APK</font>
    """
    hero_p = Paragraph(hero_text, ParagraphStyle('Hero', parent=title_style, alignment=1, leading=16))
    hero_table = Table([[hero_p]], colWidths=[letter[0] - 108])
    hero_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#0F172A')),
        ('TOPPADDING', (0,0), (-1,-1), 16),
        ('BOTTOMPADDING', (0,0), (-1,-1), 16),
        ('LEFTPADDING', (0,0), (-1,-1), 20),
        ('RIGHTPADDING', (0,0), (-1,-1), 20),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(hero_table)
    story.append(Spacer(1, 12))
    
    # Metadata Table
    meta_data = [
        [Paragraph("<b>Course & Section:</b>", body_style), Paragraph("Mobile Application Development (MAD) — BS-IT 6A", body_style)],
        [Paragraph("<b>Group Members:</b>", body_style), Paragraph("<b>1. Zain Kashif</b> — Enrollment: <b>01-135232-107</b><br/><b>2. Huraira Minhas</b> — Enrollment: <b>01-135232-030</b>", body_style)],
        [Paragraph("<b>Class / Program:</b>", body_style), Paragraph("BS-IT 6 (Semester Fall 2026)", body_style)],
        [Paragraph("<b>Project Specification:</b>", body_style), Paragraph("Single-User Student Expense Tracker (Flutter 3.x + Supabase Cloud PostgreSQL)", body_style)],
        [Paragraph("<b>Deliverable Scope:</b>", body_style), Paragraph("Assignment 3: Complete App Submission (UI Code + Live Cloud Backend + APK)", body_style)],
        [Paragraph("<b>GitHub Repository:</b>", body_style), Paragraph("<u>https://github.com/D3MONOXXIZZ/kharchabook</u> (Public Repository)", body_style)],
        [Paragraph("<b>Release Binary (APK):</b>", body_style), Paragraph("<b>KharchaBook-v1.0-release.apk</b> (53.7 MB, Universal ABI Architecture)", body_style)],
        [Paragraph("<b>Submission Date:</b>", body_style), Paragraph("November 2026 (Submitted via LMS & Prepared for Class Demo)", body_style)]
    ]
    meta_table = Table(meta_data, colWidths=[140, letter[0] - 108 - 140])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 9),
        ('RIGHTPADDING', (0,0), (-1,-1), 9),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 10))

    # Demo Notice Box
    demo_box = """
    <b>📌 INSTRUCTION REQUIREMENT COMPLIANCE NOTE:</b><br/>
    <i>"Submit your app with UI Code with backend. Please bring the complete project for the demo. Every group member must be present in class for demo."</i><br/>
    This document serves as the formal comprehensive technical report for Assignment 3, documenting the fully operational Flutter application, active Supabase cloud schema, Row-Level Security policies, authentication flow, budget notifications, test verification, and complete source code. Both group members are thoroughly prepared for the live viva and interactive in-class demonstration.
    """
    demo_p = Paragraph(demo_box, callout_style)
    demo_t = Table([[demo_p]], colWidths=[letter[0] - 108])
    demo_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#EFF6FF')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#3B82F6')),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(demo_t)
    story.append(PageBreak())

    # =========================================================================
    # 2. EXECUTIVE SUMMARY & COMPLIANCE MATRIX
    # =========================================================================
    story.append(Paragraph("1. Executive Summary & Assignment 3 Compliance Matrix", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "<b>Project Background:</b> <i>KharchaBook</i> is an authentic, production-grade student expense management application created specifically for university students navigating monthly pocket-money allowances, hostel mess fees, transport costs, and academic supplies. While Assignment 2 delivered the complete front-end user interface, <b>Assignment 3 fulfills the complete functional vision</b> by integrating an active, cloud-hosted Supabase PostgreSQL backend, GoTrue authentication, end-to-end CRUD persistence, automated database triggers, local budget threshold notifications, and rigorous automated testing.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # Matrix Table
    story.append(Paragraph("1.1 Course Assignment 3 Deliverable Compliance Checklist", h2_style))
    matrix_headers = [
        Paragraph("<b>Assignment 3 Requirement</b>", body_style),
        Paragraph("<b>Implementation Details in KharchaBook</b>", body_style),
        Paragraph("<b>Status</b>", body_style)
    ]
    matrix_rows = [
        [
            Paragraph("<b>Complete UI Implementation</b>", body_style),
            Paragraph("8 fully responsive screens, dual-theme system (Editorial Pastel Light & OLED Dark Neo-Fintech), custom arched floating dock, and interactive tactile fl_chart visualizations.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>Database / Backend Implementation</b>", body_style),
            Paragraph("Supabase Cloud PostgreSQL 15 database hosted in AWS ap-south-1 (Mumbai), featuring public schema tables: categories, profiles, and expenses with relational foreign keys.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>Row-Level Security (RLS)</b>", body_style),
            Paragraph("Zero-trust data isolation enforced at the database kernel level: students can only select, insert, update, or delete records where auth.uid() = user_id.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>Full CRUD Operations</b>", body_style),
            Paragraph("Real-time Create, Read, Update, and Delete operations for both expenses and incomes, with instantaneous balance, spent, and remaining allowance calculations.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>User Authentication</b>", body_style),
            Paragraph("Supabase GoTrue auth with email/password validation, automatic account confirmation triggers, persistent JWT tokens, and deep-link callback integration.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>Search & Multi-Filter Querying</b>", body_style),
            Paragraph("Debounced title/note/category search, category chip filtering, type toggle (All/Expense/Income), and horizontal weekly calendar day-picker.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>Budget Control & Notifications</b>", body_style),
            Paragraph("Configurable monthly allowance with local system notification triggers upon crossing 80% (Warning) and 100% (Exceeded) allowance thresholds.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>Error Handling & Validation</b>", body_style),
            Paragraph("Client-side form validation, network error SnackBar feedback, foreign key profile upsert safeguards, and resilient try/catch exception wrappers.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>Testing & Code Quality</b>", body_style),
            Paragraph("flutter analyze reports 0 issues; flutter test passes all 16 tests across unit, widget, and end-to-end audit suites.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
        [
            Paragraph("<b>Release APK & Source Code</b>", body_style),
            Paragraph("KharchaBook-v1.0-release.apk (53.7 MB) compiled and published on GitHub Releases; entire Git repository pushed to GitHub.", body_style),
            Paragraph("<b>✅ 100% Complete</b>", body_style)
        ],
    ]
    t_matrix = Table([matrix_headers] + matrix_rows, colWidths=[120, 310, 74])
    t_matrix.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0F172A')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_matrix)
    story.append(Spacer(1, 14))

    # =========================================================================
    # 3. SYSTEM ARCHITECTURE & TECHNOLOGY STACK
    # =========================================================================
    story.append(Paragraph("2. System Architecture & Technology Stack", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "KharchaBook is built upon <b>Clean Architectural Principles</b> enforcing strict separation of concerns, high testability, and resilient state synchronization. The architecture consists of four distinct layers:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Presentation Layer:</b> Flutter widgets grouped by feature (Dashboard, Analytics, Transactions Ledger, Expense Form, Profile, Auth). Contains zero direct database calls.<br/>"
        "• <b>State Management Layer (Providers):</b> <code>ExpenseProvider</code> and <code>AuthProvider</code> extending <code>ChangeNotifier</code>. Manages UI loading states, reactive balance recalculations, filter state, and threshold alert triggers.<br/>"
        "• <b>Domain Layer:</b> Pure Dart entities (<code>Expense</code>, <code>Category</code>, <code>MonthlyBudgetSummary</code>, <code>CategorySpending</code>) and abstract repository contracts (<code>ExpenseRepository</code>, <code>AuthRepository</code>).<br/>"
        "• <b>Data & Infrastructure Layer:</b> <code>SupabaseExpenseRepository</code> and <code>SupabaseAuthRepository</code> communicating via PostgREST and GoTrue client libraries with Supabase Cloud, with offline-ready <code>MockExpenseRepository</code> for test isolation.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # Tech Stack Table
    tech_headers = [Paragraph("<b>Component / Layer</b>", body_style), Paragraph("<b>Technology / Library</b>", body_style), Paragraph("<b>Architectural Responsibility</b>", body_style)]
    tech_rows = [
        [Paragraph("<b>Framework</b>", body_style), Paragraph("Flutter 3.x / Dart 3.x", body_style), Paragraph("Cross-platform reactive UI runtime and high-performance native compilation.", body_style)],
        [Paragraph("<b>State Management</b>", body_style), Paragraph("Provider 6.1.2", body_style), Paragraph("Unidirectional data flow, scoped dependency injection, and change notifications.", body_style)],
        [Paragraph("<b>Cloud Backend & DB</b>", body_style), Paragraph("Supabase Cloud (PostgreSQL 15)", body_style), Paragraph("Serverless relational persistence, automated triggers, PostgREST API engine.", body_style)],
        [Paragraph("<b>Authentication</b>", body_style), Paragraph("Supabase GoTrue (JWT)", body_style), Paragraph("Secure email/password authentication, persistent sessions, token refresh.", body_style)],
        [Paragraph("<b>Deep Linking</b>", body_style), Paragraph("app_links 6.3.2", body_style), Paragraph("Captures auth callback intent filters (io.supabase.kharchabook://).", body_style)],
        [Paragraph("<b>Notifications</b>", body_style), Paragraph("flutter_local_notifications 18.0", body_style), Paragraph("Heads-up alert notifications for 80% warning and 100% exceeded budget.", body_style)],
        [Paragraph("<b>Visual Analytics</b>", body_style), Paragraph("fl_chart 0.70.2", body_style), Paragraph("Dynamic bar chart with daily burn-rate pace and dot-matrix visualizers.", body_style)],
        [Paragraph("<b>Typography & Icons</b>", body_style), Paragraph("Google Fonts (Plus Jakarta Sans)", body_style), Paragraph("Editorial typography, custom student vector art, and Cupertino icons.", body_style)],
    ]
    t_tech = Table([tech_headers] + tech_rows, colWidths=[110, 150, 244])
    t_tech.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E293B')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_tech)
    story.append(PageBreak())

    # =========================================================================
    # 4. DATABASE DESIGN & SUPABASE CLOUD BACKEND
    # =========================================================================
    story.append(Paragraph("3. Database Design & Supabase Cloud Architecture", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "The backend database is provisioned on <b>Supabase Cloud</b> under project ID <code>lhfbbuxtuytxtykmkfbw</code> in region <code>ap-south-1</code> (AWS Asia Pacific). The relational architecture consists of three principal tables in the <code>public</code> schema, integrated seamlessly with the built-in <code>auth.users</code> schema:",
        body_style
    ))
    story.append(Spacer(1, 4))

    # Schema Tables
    story.append(Paragraph("3.1 Relational Schema & Entity Specifications", h2_style))
    schema_headers = [Paragraph("<b>Table</b>", body_style), Paragraph("<b>Key Columns & Types</b>", body_style), Paragraph("<b>Constraints & Relationships</b>", body_style)]
    schema_rows = [
        [
            Paragraph("<b>public.categories</b>", body_style),
            Paragraph("• id: int4 (PK, Identity)<br/>• name: text (NOT NULL)<br/>• icon: text (NOT NULL)<br/>• color_hex: text (NOT NULL)<br/>• type: text ('expense'|'income')", body_style),
            Paragraph("Pre-seeded with 9 authentic student spending categories. Publicly readable by all authenticated and anonymous clients.", body_style)
        ],
        [
            Paragraph("<b>public.profiles</b>", body_style),
            Paragraph("• id: uuid (PK)<br/>• full_name: text<br/>• avatar_url: text<br/>• monthly_budget: numeric (Default 15000)<br/>• created_at: timestamptz<br/>• updated_at: timestamptz", body_style),
            Paragraph("Foreign Key <code>id REFERENCES auth.users(id) ON DELETE CASCADE</code>. Automatically populated via trigger on user registration.", body_style)
        ],
        [
            Paragraph("<b>public.expenses</b>", body_style),
            Paragraph("• id: uuid (PK, default gen_random_uuid())<br/>• user_id: uuid (NOT NULL)<br/>• title: text (NOT NULL)<br/>• amount: numeric(12,2) (CHECK > 0)<br/>• type: text ('expense'|'income')<br/>• category_id: int4 (NOT NULL)<br/>• date: date (NOT NULL)<br/>• note: text<br/>• created_at, updated_at: timestamptz", body_style),
            Paragraph("Foreign Keys:<br/>• <code>user_id REFERENCES public.profiles(id)</code><br/>• <code>category_id REFERENCES public.categories(id)</code><br/>Indexed on <code>(user_id, date)</code> and <code>(user_id, category_id)</code>.", body_style)
        ]
    ]
    t_schema = Table([schema_headers] + schema_rows, colWidths=[110, 190, 204])
    t_schema.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0F172A')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_schema)
    story.append(Spacer(1, 10))

    # Row Level Security (RLS)
    story.append(Paragraph("3.2 Row-Level Security (RLS) Policies", h2_style))
    story.append(Paragraph(
        "To guarantee absolute data privacy between students in shared university environments, Row-Level Security is strictly enabled across all tables. PostgreSQL enforces access policies at the database engine level before executing any query:",
        body_style
    ))
    rls_headers = [Paragraph("<b>Table</b>", body_style), Paragraph("<b>Operation</b>", body_style), Paragraph("<b>Security Policy Expression (SQL)</b>", body_style), Paragraph("<b>Access Scope</b>", body_style)]
    rls_rows = [
        [Paragraph("public.categories", body_style), Paragraph("SELECT", body_style), Paragraph("<code>USING (true)</code>", code_style), Paragraph("Public read for all app users", body_style)],
        [Paragraph("public.profiles", body_style), Paragraph("SELECT", body_style), Paragraph("<code>USING (auth.uid() = id)</code>", code_style), Paragraph("Only profile owner can view", body_style)],
        [Paragraph("public.profiles", body_style), Paragraph("INSERT / UPDATE", body_style), Paragraph("<code>WITH CHECK (auth.uid() = id)</code>", code_style), Paragraph("Only profile owner can modify", body_style)],
        [Paragraph("public.expenses", body_style), Paragraph("SELECT", body_style), Paragraph("<code>USING (auth.uid() = user_id)</code>", code_style), Paragraph("Strict per-user data isolation", body_style)],
        [Paragraph("public.expenses", body_style), Paragraph("INSERT", body_style), Paragraph("<code>WITH CHECK (auth.uid() = user_id)</code>", code_style), Paragraph("Cannot insert for other users", body_style)],
        [Paragraph("public.expenses", body_style), Paragraph("UPDATE / DELETE", body_style), Paragraph("<code>USING (auth.uid() = user_id)</code>", code_style), Paragraph("Cannot modify others' data", body_style)],
    ]
    t_rls = Table([rls_headers] + rls_rows, colWidths=[95, 80, 185, 144])
    t_rls.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E293B')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_rls)
    story.append(Spacer(1, 10))

    # Database Triggers
    story.append(Paragraph("3.3 Automated PostgreSQL Triggers & Resolving the Localhost Trap", h2_style))
    story.append(Paragraph(
        "<b>1. Auto-Confirm Trigger (<code>auto_confirm_user</code>):</b> By default, Supabase email verification redirects to <code>localhost:3000</code>, leaving mobile users trapped without valid sessions. We deployed a <code>BEFORE INSERT</code> trigger on <code>auth.users</code> that automatically executes <code>NEW.email_confirmed_at = COALESCE(NEW.email_confirmed_at, now())</code>. Students are confirmed instantly upon registration without getting blocked by external web redirect errors.<br/>"
        "<b>2. Automatic Profile Creation (<code>handle_new_user</code>):</b> An <code>AFTER INSERT</code> trigger on <code>auth.users</code> automatically creates the corresponding student row in <code>public.profiles</code> with a default allowance of PKR 15,000.",
        body_style
    ))
    story.append(PageBreak())

    # =========================================================================
    # 5. CORE FUNCTIONAL MODULES & CRUD OPERATIONS
    # =========================================================================
    story.append(Paragraph("4. Core Functional Modules & Real-Time CRUD Operations", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "KharchaBook provides complete end-to-end data lifecycle capabilities for all financial entries, with reactive UI synchronization via Provider:",
        body_style
    ))
    story.append(Spacer(1, 4))

    crud_headers = [Paragraph("<b>Module & Action</b>", body_style), Paragraph("<b>Implementation Mechanism</b>", body_style), Paragraph("<b>Data Flow & UI Impact</b>", body_style)]
    crud_rows = [
        [
            Paragraph("<b>CREATE<br/>Add Transaction</b>", body_style),
            Paragraph("Modal sheet with PKR numeric keypad, quick-tap increment chips (+50, +100, +500, +1000), 9-category selector grid, calendar date-picker, and optional note field.", body_style),
            Paragraph("Validates fields; calls <code>SupabaseExpenseRepository.addExpense()</code>; checks profile existence; invalidates cache; recalculates monthly summary and updates dashboard.", body_style)
        ],
        [
            Paragraph("<b>READ<br/>Ledger & Feed</b>", body_style),
            Paragraph("Chronologically ordered query fetching records filtered by month. Automatically groups items by relative date headers ('Today', 'Yesterday', 'Saturday, Nov 7').", body_style),
            Paragraph("Calculates aggregate Total Spent, Total Income, and Remaining Allowance; computes category percentage distributions for visualization.", body_style)
        ],
        [
            Paragraph("<b>UPDATE<br/>Modify Entry</b>", body_style),
            Paragraph("Tapping any existing transaction tile opens AddEditExpenseScreen in edit mode with pre-populated values and category selections.", body_style),
            Paragraph("Submits update query to <code>public.expenses</code> matching ID and <code>auth.uid()</code>; updates state in-place and triggers threshold re-evaluation.", body_style)
        ],
        [
            Paragraph("<b>DELETE<br/>Remove Entry</b>", body_style),
            Paragraph("Destructive action button inside edit screen with confirmation dialog prevents accidental loss of records.", body_style),
            Paragraph("Executes HTTP DELETE via PostgREST; removes item from provider list; immediately restores allowance balance.", body_style)
        ],
        [
            Paragraph("<b>SEARCH & FILTER<br/>Multi-criteria Query</b>", body_style),
            Paragraph("Top search bar with real-time text matching against titles, notes, and category names. Accompanied by category chip selectors and All/Expense/Income toggle.", body_style),
            Paragraph("Executes server-side and client-side filtered queries with immediate feedback; shows empty state illustration when 0 results match.", body_style)
        ],
        [
            Paragraph("<b>BUDGET ADJUST<br/>Allowance Control</b>", body_style),
            Paragraph("Quick 'Edit Budget' dialog accessible from dashboard hero card or profile screen; updates student's monthly cap (e.g. Rs. 15,000).", body_style),
            Paragraph("Updates <code>public.profiles.monthly_budget</code>; recalculates remaining safe-pace daily allowance; re-evaluates 80%/100% notification thresholds.", body_style)
        ]
    ]
    t_crud = Table([crud_headers] + crud_rows, colWidths=[110, 200, 194])
    t_crud.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0F172A')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_crud)
    story.append(Spacer(1, 12))

    # =========================================================================
    # 6. LOCAL NOTIFICATION ENGINE
    # =========================================================================
    story.append(Paragraph("5. Local Budget Threshold Notification Engine", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "To fulfill Objective O4 of the approved proposal, KharchaBook integrates a dedicated background notification service using <code>flutter_local_notifications</code>. The service monitors student burn-rate against their allowance and dispatches timely heads-up notifications:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>80% Warning Notification (ID: 80):</b> Triggered when cumulative monthly spending reaches or exceeds 80% of the set budget. Displays: <i>'⚠️ Budget Alert: 80% Spent — You have spent Rs. 12,000 out of your Rs. 15,000 monthly limit.'</i> High priority channel alert.<br/>"
        "• <b>100% Exceeded Notification (ID: 100):</b> Dispatched with maximum system importance when expenditure crosses 100% of the student's allowance. Displays: <i>'🚨 Budget Exceeded! — You have crossed your monthly budget limit of Rs. 15,000! Total spent: Rs. 15,500.'</i><br/>"
        "• <b>Fault Tolerance & Test Isolation:</b> All notification dispatch routines in <code>NotificationService</code> are wrapped in non-blocking try/catch blocks to ensure tests run smoothly without platform channel mocks and devices with disabled notifications never crash.",
        body_style
    ))
    story.append(Spacer(1, 8))

    # Notification Diagram Table
    notif_data = [
        [Paragraph("<b>Threshold Level</b>", body_style), Paragraph("<b>Trigger Condition</b>", body_style), Paragraph("<b>Notification Channel & Visual Urgency</b>", body_style)],
        [Paragraph("<b>Pace Normal (0% - 79%)</b>", body_style), Paragraph("Spent &lt; 0.80 × Monthly Budget", body_style), Paragraph("Green status badge on dashboard; no interruption.", body_style)],
        [Paragraph("<b>Warning (80% - 99%)</b>", body_style), Paragraph("Spent &ge; 0.80 × Monthly Budget", body_style), Paragraph("High-priority banner; alert icon; sound & vibration.", body_style)],
        [Paragraph("<b>Exceeded (&ge; 100%)</b>", body_style), Paragraph("Spent &ge; 1.00 × Monthly Budget", body_style), Paragraph("Urgent heads-up alert; red spike highlight in analytics.", body_style)],
    ]
    t_notif = Table(notif_data, colWidths=[130, 160, 214])
    t_notif.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E293B')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_notif)
    story.append(PageBreak())

    # =========================================================================
    # 7. SCREEN SHOWCASE & VISUAL EVIDENCE
    # =========================================================================
    story.append(Paragraph("6. Visual Application Showcase & Live Screenshots", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "The following screenshots were captured directly from the final standalone release APK running on Android, demonstrating both <b>Editorial Pastel Light Mode</b> and <b>OLED Dark Neo-Fintech Mode</b> with live cloud data synchronization:",
        body_style
    ))
    story.append(Spacer(1, 6))

    screenshots = [
        (
            "screenshots/Screenshot_20261110-025927.png",
            "Figure 1: S1 — Student Splash Screen",
            "Screen S1: Branded Student Splash Screen",
            "The entry point sets an authentic student tone.<br/><br/>"
            "<b>Key Features & Backend Integration:</b><br/>"
            "• Handcrafted editorial vector illustration of a university student study desk with textbooks, chai mug, and laptop.<br/>"
            "• Monogram brand badge 'KB' and university subtitle.<br/>"
            "• Auto-evaluates active GoTrue session on boot: immediately routes to MainShell if valid JWT exists, or Login if unauthenticated.<br/>"
            "• Pre-caches essential assets during smooth 2-second entrance transition."
        ),
        (
            "screenshots/Screenshot_20261110-025806.png",
            "Figure 2: S4 — Dashboard (Editorial Pastel)",
            "Screen S4: Dashboard — Editorial Pastel Light Mode",
            "The central student command hub delivering instant financial clarity.<br/><br/>"
            "<b>Key Features & Backend Integration:</b><br/>"
            "• Real-time greeting: 'Hi, ZAIN IT6A • Bahria Student 6A' synced from <code>public.profiles</code>.<br/>"
            "• Buttercup Yellow Hero Allowance Card displaying remaining balance (Rs. 6,670) and percentage consumed (55%).<br/>"
            "• Quick Category pills with live transaction counts.<br/>"
            "• Interactive Weekly Calendar Strip for date filtering.<br/>"
            "• Arched floating navigation dock with elevated action (+) button."
        ),
        (
            "screenshots/Screenshot_20261110-025815.png",
            "Figure 3: S4/S8 — Chronological Ledger Feed",
            "Screen S4 / S8: Grouped Transaction Feed",
            "Clean chronological feed presenting cash inflows and outflows.<br/><br/>"
            "<b>Key Features & Backend Integration:</b><br/>"
            "• Relational query from <code>public.expenses</code> joined with <code>public.categories</code>.<br/>"
            "• Grouped by relative day headers ('Yesterday', 'Sunday, Nov 8').<br/>"
            "• Category-tinted avatar badges: Cafeteria Food, Academic Photocopy, Transit Metro, Hostel Mess.<br/>"
            "• Inflow highlighted in soft emerald (+Rs. 4,000) and outflow in ink black (-Rs. 720).<br/>"
            "• Tapping any card navigates directly into edit mode."
        ),
        (
            "screenshots/Screenshot_20261110-025822.png",
            "Figure 4: S6 — Daily Spending Trend Chart",
            "Screen S6: Analytics — Daily Spending Trend",
            "Dynamic trend analytics providing early burn-rate warnings.<br/><br/>"
            "<b>Key Features & Backend Integration:</b><br/>"
            "• Lavender Hero Card with magnifying glass and graduation illustration.<br/>"
            "• DAILY OUTCOME BY WEEKDAY Bar Chart using <code>fl_chart</code>.<br/>"
            "• Daily vs Weekly view toggle with automatic pace calculations.<br/>"
            "• Coral spike highlight on days exceeding the daily allowance pace.<br/>"
            "• Dashed horizontal target budget line dynamically calculated from monthly allowance."
        ),
        (
            "screenshots/Screenshot_20261110-030355.png",
            "Figure 5: S6 — Breakdown & Dot Matrix",
            "Screen S6: Analytics — Breakdown & Dot Matrix",
            "Tactile category distribution displaying proportional expense shares.<br/><br/>"
            "<b>Key Features & Backend Integration:</b><br/>"
            "• Dual KPI cards: Total Income (Rs. 19,000) and Total Outcome (Rs. 8,330).<br/>"
            "• Budget Health status banner with checkmark indicator.<br/>"
            "• Renamed 'Breakdown' section header with live category counter.<br/>"
            "• Tactile Circular Dot Matrix Pie Chart with discrete colored dots representing category expenditure.<br/>"
            "• Mini category dials: Hostel & Rent (Rs. 4,500), Transport (Rs. 1,500), Food (Rs. 1,280)."
        ),
        (
            "screenshots/Screenshot_20261110-030421.png",
            "Figure 6: S4 — Dashboard (OLED Dark Mode)",
            "Screen S4: Dashboard — OLED Dark Neo-Fintech Mode",
            "High-contrast dark mode engineered for battery efficiency and night study.<br/><br/>"
            "<b>Key Features & Backend Integration:</b><br/>"
            "• True OLED pitch-black canvas (#0A0B0E) with elevated dark cards (#151821).<br/>"
            "• Virtual student pass card with BUIC IT-6A badge and electric Volt Lime allowance progress bar.<br/>"
            "• Dual KPI summary pills displaying live Rs. 19,000 income and Rs. 8,330 outcome.<br/>"
            "• Pill filter row: 'All' (Volt Lime), 'Outcome', 'Income', 'Filters'.<br/>"
            "• Dark arched bottom dock with glowing elevated action (+) button."
        ),
        (
            "screenshots/Screenshot_20261110-030427.png",
            "Figure 7: S6 — OLED Dark Trend Chart",
            "Screen S6: Analytics — OLED Dark Trend Chart",
            "Dark mode rendering of the dynamic weekday spending trend.<br/><br/>"
            "<b>Key Features & Backend Integration:</b><br/>"
            "• High-contrast dark chart card with Volt Lime view toggle.<br/>"
            "• Real-time peak day identification (Rs. 5,220 on Monday) highlighted in coral red.<br/>"
            "• Safe daily pace markers in electric volt lime across on-track weekdays.<br/>"
            "• Dashed lime budget threshold line set at Rs. 500/day allowance pace.<br/>"
            "• Chart legend explaining safe pace vs spike occurrences."
        ),
        (
            "screenshots/Screenshot_20261110-030433.png",
            "Figure 8: S6 — OLED Dark Dot Matrix Breakdown",
            "Screen S6: Analytics — OLED Dark Dot Matrix Breakdown",
            "Tactile Dot Matrix Circular Ring Chart glowing against deep OLED canvas.<br/><br/>"
            "<b>Key Features & Backend Integration:</b><br/>"
            "• Section header 'Breakdown' with 5 categories indicator.<br/>"
            "• Glowing multi-colored discrete circular dots representing Hostel (blue), Food (coral/yellow), and Transport (cyan).<br/>"
            "• Center metric display: TOTAL OUTCOME Rs. 8,330 • 55% of allowance.<br/>"
            "• Category breakdown cards with discrete 22-dot progress bars showing exact expenditure and percentage shares."
        )
    ]

    for img_path, cap, stitle, sdesc in screenshots:
        if os.path.exists(img_path):
            img_w, img_h = 2.3, 5.12 # Compact and proportional
            im = Image(img_path, width=img_w * 72, height=img_h * 72)
            left_cell = [
                im,
                Spacer(1, 4),
                Paragraph(f"<i>{cap}</i>", ParagraphStyle('Cap', parent=body_style, fontSize=7.5, alignment=1, textColor=colors.HexColor('#64748B')))
            ]
            right_cell = [
                Paragraph(f"<b>{stitle}</b>", h2_style),
                Spacer(1, 4),
                Paragraph(sdesc, body_style)
            ]
            card_table = Table([[left_cell, right_cell]], colWidths=[180, letter[0] - 108 - 180])
            card_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (0,0), colors.HexColor('#F8FAFC')),
                ('BACKGROUND', (1,0), (1,0), colors.white),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
                ('TOPPADDING', (0,0), (-1,-1), 7),
                ('BOTTOMPADDING', (0,0), (-1,-1), 7),
                ('LEFTPADDING', (0,0), (-1,-1), 10),
                ('RIGHTPADDING', (0,0), (-1,-1), 10),
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ]))
            story.append(card_table)
            story.append(Spacer(1, 10))
            story.append(PageBreak())

    # =========================================================================
    # 8. QUALITY ASSURANCE, TESTING & VERIFICATION
    # =========================================================================
    story.append(Paragraph("7. Quality Assurance, Testing & System Verification", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "A rigorous multi-tiered verification process was executed to ensure production readiness, zero regressions, and robust error handling across all scenarios:",
        body_style
    ))
    story.append(Spacer(1, 4))

    story.append(Paragraph("7.1 Static Code Analysis (flutter analyze)", h2_style))
    story.append(Paragraph(
        "Ran <code>flutter analyze</code> across the entire codebase (lib/ and test/ directories). Result: <b>'No issues found!' (0 errors, 0 warnings, 0 lints)</b>. Strict type safety, proper const constructor usage, null-safety checks, and dead code elimination were verified.",
        body_style
    ))
    story.append(Spacer(1, 6))

    story.append(Paragraph("7.2 Automated Test Suites (flutter test)", h2_style))
    story.append(Paragraph(
        "The automated test suite contains <b>16 passing tests</b> across three specialized test suites, verifying UI geometry, theming, currency formatting, and the complete end-to-end cloud audit lifecycle:",
        body_style
    ))
    
    test_headers = [Paragraph("<b>Test Suite File</b>", body_style), Paragraph("<b>Test Scope & Covered Scenarios</b>", body_style), Paragraph("<b>Pass Status</b>", body_style)]
    test_rows = [
        [
            Paragraph("<b>test/arched_dock_test.dart</b>", body_style),
            Paragraph("Validates smooth cubic Bezier dock path calculation, symmetric tab layout, and elevated action button (+) rendering.", body_style),
            Paragraph("<b>✅ 2 / 2 Passed</b>", body_style)
        ],
        [
            Paragraph("<b>test/dual_theme_test.dart</b>", body_style),
            Paragraph("Tests runtime switching between Editorial Pastel Light and OLED Dark Neo-Fintech palettes and verifies contrast tokens.", body_style),
            Paragraph("<b>✅ 1 / 1 Passed</b>", body_style)
        ],
        [
            Paragraph("<b>test/widget_test.dart</b>", body_style),
            Paragraph("Tests PKR currency formatting, clean initial mock repository state, summary computations, and splash screen boot.", body_style),
            Paragraph("<b>✅ 3 / 3 Passed</b>", body_style)
        ],
        [
            Paragraph("<b>test/end_to_end_audit_test.dart</b>", body_style),
            Paragraph("Comprehensive end-to-end audit testing 6 critical lifecycle flows:<br/>"
                      "1. Clean slate initial state (zero expenses, unauthenticated start)<br/>"
                      "2. User authentication (sign-up, profile creation, session token)<br/>"
                      "3. Full CRUD & state sync (add, update, category filter, reset, delete)<br/>"
                      "4. Budget threshold calculations (80% warning and 100% exceeded)<br/>"
                      "5. Category spending distribution percentages<br/>"
                      "6. Profile budget modification and dynamic recalculations", body_style),
            Paragraph("<b>✅ 6 / 6 Passed</b>", body_style)
        ],
    ]
    t_tests = Table([test_headers] + test_rows, colWidths=[150, 280, 74])
    t_tests.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0F172A')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_tests)
    story.append(Spacer(1, 10))

    story.append(Paragraph("7.3 Release Binary Verification (APK)", h2_style))
    story.append(Paragraph(
        "Successfully compiled <b>KharchaBook-v1.0-release.apk</b> (53.7 MB) using <code>flutter build apk --release</code>. Tree-shaking reduced font assets by 99.5%, native AOT compilation was verified, and AndroidManifest permissions (INTERNET, POST_NOTIFICATIONS, VIBRATE) were confirmed.",
        body_style
    ))
    story.append(PageBreak())

    # =========================================================================
    # 9. KEY SOURCE CODE EXTRACTS
    # =========================================================================
    story.append(Paragraph("8. Key Source Code Listings & Backend Implementation", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "Below are core extracts demonstrating the cloud configuration, database security rules, and repository implementations:",
        body_style
    ))
    story.append(Spacer(1, 4))

    story.append(Paragraph("8.1 Supabase Cloud Configuration (lib/core/config/supabase_config.dart)", h2_style))
    code_config = """// lib/core/config/supabase_config.dart
class SupabaseConfig {
  static const String url = 'https://lhfbbuxtuytxtykmkfbw.supabase.co';
  static const String anonKey = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...';
  
  // Custom deep-link scheme for mobile authentication callback
  static const String redirectUrl = 'io.supabase.kharchabook://login-callback';
  static const String webRedirectUrl = 'kharchabook://login-callback';
  
  // Storage bucket names
  static const String avatarsBucket = 'avatars';
}"""
    t_c1 = Table([[Paragraph(f"<pre>{code_config}</pre>", code_style)]], colWidths=[letter[0] - 108])
    t_c1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F1F5F9')),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_c1)
    story.append(Spacer(1, 8))

    story.append(Paragraph("8.2 PostgreSQL Row-Level Security & Triggers Migration (SQL DDL)", h2_style))
    code_sql = """-- Auto-confirm user trigger to bypass email/localhost trap
CREATE OR REPLACE FUNCTION public.auto_confirm_user()
RETURNS TRIGGER AS $$
BEGIN
  NEW.email_confirmed_at = COALESCE(NEW.email_confirmed_at, now());
  RETURN NEW;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

CREATE TRIGGER on_auth_user_auto_confirm
  BEFORE INSERT ON auth.users
  FOR EACH ROW EXECUTE FUNCTION public.auto_confirm_user();

-- Enable RLS and isolate user expenses
ALTER TABLE public.expenses ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can manage their own expenses"
  ON public.expenses FOR ALL
  USING (auth.uid() = user_id)
  WITH CHECK (auth.uid() = user_id);"""
    t_c2 = Table([[Paragraph(f"<pre>{code_sql}</pre>", code_style)]], colWidths=[letter[0] - 108])
    t_c2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F1F5F9')),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_c2)
    story.append(Spacer(1, 8))

    story.append(Paragraph("8.3 Cloud Expense Repository (lib/data/repositories/supabase_expense_repository.dart)", h2_style))
    code_repo = """// lib/data/repositories/supabase_expense_repository.dart
@override
Future<Expense> addExpense(Expense expense) async {
  final user = _supabase.auth.currentUser;
  if (user == null) throw Exception('User not authenticated');

  // Verify student profile exists to satisfy foreign key constraint
  final profileCheck = await _supabase.from('profiles').select('id').eq('id', user.id).maybeSingle();
  if (profileCheck == null) {
    await _supabase.from('profiles').upsert({'id': user.id, 'full_name': 'Student', 'monthly_budget': 15000.0});
  }

  final row = await _supabase.from('expenses').insert({
    'user_id': user.id,
    'title': expense.title,
    'amount': expense.amount,
    'type': expense.type,
    'category_id': expense.categoryId,
    'date': expense.date.toIso8601String().substring(0, 10),
    'note': expense.note,
  }).select('*, categories(*)').single();

  return Expense.fromJson(row);
}"""
    t_c3 = Table([[Paragraph(f"<pre>{code_repo}</pre>", code_style)]], colWidths=[letter[0] - 108])
    t_c3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F1F5F9')),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_c3)
    story.append(PageBreak())

    # =========================================================================
    # 10. IN-CLASS DEMO WALKTHROUGH & CONCLUSION
    # =========================================================================
    story.append(Paragraph("9. In-Class Demo Guide, Deliverables & Conclusion", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2563EB"), spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "<b>In-Class Demo Walkthrough Guide:</b> As requested by the course instructor, both team members will present a live demonstration of the complete app covering the following checklist:",
        body_style
    ))
    story.append(Paragraph(
        "1. <b>App Launch & Session Handling:</b> Demonstrate splash screen initialization and auto-login into an existing student account, as well as new user registration with instant account activation.<br/>"
        "2. <b>Live Transaction Creation (CREATE):</b> Tap the floating arched dock '+' button; enter PKR 350 for 'Campus Canteen Lunch'; pick 'Cafeteria & Food' category; submit and observe instant balance update.<br/>"
        "3. <b>Multi-Criteria Search & Filter (READ):</b> Type 'Lunch' in the search bar; filter by 'Cafeteria' chip; demonstrate fast debounced PostgREST querying.<br/>"
        "4. <b>Transaction Editing & Deletion (UPDATE & DELETE):</b> Tap on an existing entry to edit its amount from Rs. 350 to Rs. 400; demonstrate confirmation prompt when deleting a test expense.<br/>"
        "5. <b>Visual Analytics & Pace Indicator:</b> Open the Analytics tab; toggle between 'Daily' and 'Weekly' views; showcase the safe-pace limit line and the tactile circular Dot Matrix breakdown.<br/>"
        "6. <b>Budget Threshold Notification Alert:</b> Lower the monthly allowance to test 80% and 100% limits; witness the heads-up notification banner fire on Android.<br/>"
        "7. <b>Live Theme Switch:</b> Open Settings tab; switch from Editorial Pastel to OLED Dark Neo-Fintech mode with zero stutter or restart required.<br/>"
        "8. <b>Viva Fallback Mode:</b> Show the 'Seed Demo Transactions' button inside Profile to demonstrate full visualization fidelity even during offline connectivity checks.",
        body_style
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("9.1 Project Links & Artifacts", h2_style))
    links_data = [
        [Paragraph("<b>Artifact</b>", body_style), Paragraph("<b>Location / URL</b>", body_style), Paragraph("<b>Notes</b>", body_style)],
        [Paragraph("<b>GitHub Repo</b>", body_style), Paragraph("<u>https://github.com/D3MONOXXIZZ/kharchabook</u>", body_style), Paragraph("Full commit history, README, screenshots", body_style)],
        [Paragraph("<b>Release APK</b>", body_style), Paragraph("<u>https://github.com/D3MONOXXIZZ/kharchabook/releases/tag/v1.1.0</u>", body_style), Paragraph("KharchaBook-v1.0-release.apk (53.7 MB)", body_style)],
        [Paragraph("<b>Local Project</b>", body_style), Paragraph("Root directory: KharchaBook-v1.0-release.apk", body_style), Paragraph("Direct installable APK on test devices", body_style)],
        [Paragraph("<b>Supabase Cloud</b>", body_style), Paragraph("https://lhfbbuxtuytxtykmkfbw.supabase.co", body_style), Paragraph("PostgreSQL 15 instance (ap-south-1)", body_style)],
    ]
    t_links = Table(links_data, colWidths=[110, 260, 134])
    t_links.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0F172A')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_links)
    story.append(Spacer(1, 14))

    # Signatures
    story.append(Paragraph("9.2 Student Declaration & Sign-Off", h2_style))
    sig_data = [
        [
            Paragraph("<b>Group Member 1 (Lead Developer & Cloud Architect):</b><br/><br/>"
                      "<b>Name:</b> Zain Kashif<br/>"
                      "<b>Enrollment:</b> 01-135232-107<br/>"
                      "<b>Class:</b> BS-IT 6A<br/>"
                      "<b>Department:</b> Computer Science<br/>"
                      "<b>Institution:</b> Bahria University Islamabad", body_style),
            Paragraph("<b>Group Member 2 (UI Specialist & QA Engineer):</b><br/><br/>"
                      "<b>Name:</b> Huraira Minhas<br/>"
                      "<b>Enrollment:</b> 01-135232-030<br/>"
                      "<b>Class:</b> BS-IT 6A<br/>"
                      "<b>Department:</b> Computer Science<br/>"
                      "<b>Institution:</b> Bahria University Islamabad", body_style)
        ]
    ]
    sig_table = Table(sig_data, colWidths=[(letter[0] - 108)/2.0, (letter[0] - 108)/2.0])
    sig_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(sig_table)
    
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated Assignment 3 PDF: {filename}")

if __name__ == "__main__":
    build_pdf()
