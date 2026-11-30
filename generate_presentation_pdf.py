import os
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

# 16:9 Widescreen slide dimensions in points (13.333 in x 7.5 in = 960 pt x 540 pt)
SLIDE_W, SLIDE_H = 960, 540

class SlideCanvas(canvas.Canvas):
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
            self.draw_slide_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_slide_decorations(self, total_slides):
        self.saveState()
        # Slide number bottom-right
        self.setFont("Helvetica-Bold", 9)
        if self._pageNumber == 1 or self._pageNumber == total_slides:
            # Dark slide
            self.setFillColor(colors.HexColor("#64748B"))
        else:
            self.setFillColor(colors.HexColor("#94A3B8"))
            # Bottom line on content slides
            self.setStrokeColor(colors.HexColor("#E2E8F0"))
            self.setLineWidth(0.6)
            self.line(40, 26, SLIDE_W - 40, 26)
            
            # Category on top
            self.setFont("Helvetica-Bold", 8)
            self.setFillColor(colors.HexColor("#2563EB"))
            self.drawString(40, SLIDE_H - 26, "BAHRIA UNIVERSITY ISLAMABAD • DEPARTMENT OF COMPUTER SCIENCE • MAD BS-IT 6A")
            
            # Subtle top line
            self.line(40, SLIDE_H - 32, SLIDE_W - 40, SLIDE_H - 32)
            
        self.drawRightString(SLIDE_W - 40, 14, f"Slide {self._pageNumber} of {total_slides}")
        self.restoreState()

def build_pdf_presentation(filename="Assignment4_Project_Presentation_KharchaBook_IT6A.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=(SLIDE_W, SLIDE_H),
        leftMargin=40,
        rightMargin=40,
        topMargin=36,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()

    title_slide_title = ParagraphStyle(
        'TitleSlideTitle',
        fontName='Helvetica-Bold',
        fontSize=36,
        leading=42,
        textColor=colors.white
    )

    title_slide_sub = ParagraphStyle(
        'TitleSlideSub',
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#60A5FA')
    )

    title_slide_desc = ParagraphStyle(
        'TitleSlideDesc',
        fontName='Helvetica',
        fontSize=15,
        leading=20,
        textColor=colors.HexColor('#CBD5E1')
    )

    slide_title_style = ParagraphStyle(
        'SlideTitle',
        fontName='Helvetica-Bold',
        fontSize=19,
        leading=23,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=12
    )

    card_header_style = ParagraphStyle(
        'CardHeader',
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#2563EB'),
        spaceAfter=6
    )

    card_body_style = ParagraphStyle(
        'CardBody',
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#334155'),
        spaceAfter=4
    )

    card_body_bold = ParagraphStyle(
        'CardBodyBold',
        parent=card_body_style,
        fontName='Helvetica-Bold',
        textColor=colors.HexColor('#0F172A')
    )

    story = []

    # =========================================================================
    # SLIDE 1: Title Slide
    # =========================================================================
    s1_left = [
        Paragraph("ASSIGNMENT 4 — FINAL PROJECT PRESENTATION", title_slide_sub),
        Spacer(1, 8),
        Paragraph("KharchaBook", title_slide_title),
        Spacer(1, 6),
        Paragraph("A Tailor-Made Student Expense Manager with Flutter & Supabase Cloud", title_slide_desc),
        Spacer(1, 24),
        Paragraph("<b>Course:</b> Mobile Application Development (MAD) — BS-IT 6A<br/><b>Institution:</b> Bahria University Islamabad • Department of Computer Science", ParagraphStyle('Uni', parent=title_slide_desc, fontSize=11, leading=15, textColor=colors.HexColor('#94A3B8'))),
        Spacer(1, 14),
        Paragraph("<b>Group Members & Presenters:</b><br/>"
                  "1. <b>Zain Kashif</b> — Enrollment: <b>01-135232-107</b> (Lead Developer & Cloud Architect)<br/>"
                  "2. <b>Huraira Minhas</b> — Enrollment: <b>01-135232-030</b> (UI Specialist & QA Engineer)",
                  ParagraphStyle('Pres', parent=title_slide_desc, fontSize=11, leading=16, textColor=colors.HexColor('#E2E8F0')))
    ]

    s1_right = [
        Paragraph("<b>DELIVERABLE HIGHLIGHTS:</b>", ParagraphStyle('DelH', fontName='Helvetica-Bold', fontSize=12, leading=16, textColor=colors.HexColor('#10B981'))),
        Spacer(1, 10),
        Paragraph("• Complete UI Implementation (8 Feature Screens)<br/>"
                  "• Live Supabase PostgreSQL 15 Cloud Database<br/>"
                  "• Strict Row-Level Security (RLS) Enforced<br/>"
                  "• Automated Email Auto-Confirm Triggers<br/>"
                  "• 80% Warning & 100% Exceeded Notifications<br/>"
                  "• fl_chart Dynamic Bar Chart & Dot Matrix Pie<br/>"
                  "• Dual Theme: Editorial Pastel & OLED Dark<br/>"
                  "• Production Release APK (53.7 MB)<br/>"
                  "• 16 / 16 Automated Test Cases Passed (0 Issues)",
                  ParagraphStyle('DelB', fontName='Helvetica', fontSize=10, leading=16, textColor=colors.HexColor('#F8FAFC')))
    ]

    t_s1 = Table([[s1_left, s1_right]], colWidths=[540, 320])
    t_s1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#0F172A')),
        ('TOPPADDING', (0,0), (-1,-1), 32),
        ('BOTTOMPADDING', (0,0), (-1,-1), 32),
        ('LEFTPADDING', (0,0), (-1,-1), 36),
        ('RIGHTPADDING', (0,0), (-1,-1), 36),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_s1)
    story.append(PageBreak())

    # Helper function to generate clean 2-column or 3-column content slides
    def add_standard_slide(title, left_content, right_content, col_widths=[430, 430]):
        story.append(Paragraph(title, slide_title_style))
        story.append(Spacer(1, 4))
        tbl = Table([[left_content, right_content]], colWidths=col_widths)
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), colors.HexColor('#F8FAFC')),
            ('BACKGROUND', (1,0), (1,0), colors.white),
            ('BOX', (0,0), (-1,-1), 0.6, colors.HexColor('#CBD5E1')),
            ('INNERGRID', (0,0), (-1,-1), 0.6, colors.HexColor('#E2E8F0')),
            ('TOPPADDING', (0,0), (-1,-1), 16),
            ('BOTTOMPADDING', (0,0), (-1,-1), 16),
            ('LEFTPADDING', (0,0), (-1,-1), 18),
            ('RIGHTPADDING', (0,0), (-1,-1), 18),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        story.append(tbl)
        story.append(PageBreak())

    # =========================================================================
    # SLIDE 2: Introduction & Purpose
    # =========================================================================
    s2_left = [
        Paragraph("The Student Finance Dilemma", card_header_style),
        Paragraph("<b>Generic Budgeting Tools Fail Students:</b> Commercial personal finance apps are burdened with credit score monitoring, tax deductions, investment portfolios, and mortgages. None of these align with the life of a university student.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>The Cashflow Vacuum:</b> Students live on fixed monthly allowances (Rs. 10,000–25,000) or hostel mess stipends. Transactions take place in micro-cash payments: canteen samosa/chai, rickshaws, and campus photocopying.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>The 20th-of-the-Month Collapse:</b> Without proactive pacing, students exhaust their funds 10 days before month-end and are forced to borrow or compromise their daily meals.", card_body_style),
    ]
    s2_right = [
        Paragraph("The KharchaBook Solution", card_header_style),
        Paragraph("<b>1. Sub-10-Second Expense Logging:</b> Big numeric hero input with rapid increment chips (+50, +100, +500, +1000) makes logging instant.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>2. 9 Authentic Student Categories:</b> Cafeteria & Food, Metro & Transit, Hostel & Mess, Print & Photocopy, Medicine, Gaming & Fun, Pocket Money, Academic Gig, and Misc.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>3. Daily Safe-Pace Line:</b> Automatically computes <i>(Allowance / Days in Month)</i> and warns when daily spending exceeds this target.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>4. Proactive Threshold Warnings:</b> Pushes notifications at 80% and 100% threshold consumption before money runs out.", card_body_style),
    ]
    add_standard_slide("1. Introduction & Purpose of KharchaBook", s2_left, s2_right)

    # =========================================================================
    # SLIDE 3: Problem Statement & Objectives
    # =========================================================================
    s3_left = [
        Paragraph("Problem Statement", card_header_style),
        Paragraph("Undergraduate university students frequently struggle to manage their monthly allowances due to untracked daily cash spending on campus food, transport, and semester printing. Without a fast, student-centered tool, they lack visibility into their burn rate, leading to early allowance depletion and academic stress.", card_body_style),
        Spacer(1, 8),
        Paragraph("Target Audience Profile", card_header_style),
        Paragraph("• <b>Hostel Students:</b> Managing mess bills, grocery shares, and late-night study snacks.<br/>"
                  "• <b>Day Scholars / Commuters:</b> Tracking daily metro card recharges, bus fares, and fuel.<br/>"
                  "• <b>Undergraduate Cohorts (BS-IT):</b> Balancing semester photocopy dues and lab manual fees.", card_body_style),
    ]
    s3_right = [
        Paragraph("Project Objectives (O1 – O5)", card_header_style),
        Paragraph("<b>• O1 — Frictionless Logging:</b> Create expenses/incomes in under 10 seconds with quick chips and student categories.", card_body_style),
        Paragraph("<b>• O2 — Real-Time Visual Insights:</b> Interactive weekday spending trend bar chart with safe-pace limit line and circular Dot Matrix breakdown.", card_body_style),
        Paragraph("<b>• O3 — Search & Filtering:</b> Instant debounced search by title, note, or category, paired with horizontal calendar day-filtering.", card_body_style),
        Paragraph("<b>• O4 — Budget Alerts:</b> Background local notifications fired when total spending reaches 80% (Warning) and 100% (Exceeded) limits.", card_body_style),
        Paragraph("<b>• O5 — Cloud Security:</b> Supabase PostgreSQL persistence with Row-Level Security (RLS) guaranteeing absolute student privacy.", card_body_style),
    ]
    add_standard_slide("2. Problem Statement & Project Objectives", s3_left, s3_right)

    # =========================================================================
    # SLIDE 4: System Architecture & Tech Stack
    # =========================================================================
    s4_left = [
        Paragraph("Clean Layered Architecture", card_header_style),
        Paragraph("<b>1. Presentation Layer (Flutter):</b> 8 feature screens, dual-theme styling (Editorial Pastel & OLED Dark), and custom Arched Dock.", card_body_style),
        Paragraph("<b>2. State Layer (Provider 6.1.2):</b> <code>ExpenseProvider</code> and <code>AuthProvider</code> managing reactive state, balance math, and notification triggers.", card_body_style),
        Paragraph("<b>3. Domain Layer:</b> Pure Dart entities (<code>Expense</code>, <code>Category</code>, <code>MonthlyBudgetSummary</code>) and abstract repository contracts.", card_body_style),
        Paragraph("<b>4. Data Layer:</b> <code>SupabaseExpenseRepository</code> and <code>SupabaseAuthRepository</code> communicating via PostgREST and GoTrue.", card_body_style),
    ]
    s4_right = [
        Paragraph("Technical Stack & Dependencies", card_header_style),
        Paragraph("• <b>UI Framework:</b> Flutter 3.x / Dart 3.x (Cross-Platform Reactive Engine)<br/>"
                  "• <b>Cloud Backend:</b> Supabase Cloud (PostgreSQL 15, AWS ap-south-1 Mumbai)<br/>"
                  "• <b>Authentication:</b> Supabase GoTrue with persistent JWT access tokens<br/>"
                  "• <b>Security:</b> PostgreSQL Row-Level Security (RLS) policies<br/>"
                  "• <b>Notifications:</b> <code>flutter_local_notifications (18.0)</code><br/>"
                  "• <b>Charts & Graphs:</b> <code>fl_chart (0.70.2)</code><br/>"
                  "• <b>Deep Linking:</b> <code>app_links (6.3.2)</code> (io.supabase.kharchabook://)<br/>"
                  "• <b>Typography:</b> Google Fonts (Plus Jakarta Sans)", card_body_style),
    ]
    add_standard_slide("3. System Architecture & Technical Stack", s4_left, s4_right)

    # =========================================================================
    # SLIDE 5: Database Schema & Row-Level Security
    # =========================================================================
    s5_left = [
        Paragraph("Relational Schema Specifications", card_header_style),
        Paragraph("<b>1. public.categories:</b> 9 student categories (id, name, icon, color_hex, type). Public read access for authenticated and anon users.", card_body_style),
        Spacer(1, 3),
        Paragraph("<b>2. public.profiles:</b> id (UUID PK -> auth.users.id), full_name, avatar_url, monthly_budget (Default PKR 15,000). RLS restricted: <code>auth.uid() = id</code>.", card_body_style),
        Spacer(1, 3),
        Paragraph("<b>3. public.expenses:</b> id (UUID PK), user_id (FK -> profiles.id), title, amount, type, category_id (FK -> categories.id), date, note. RLS restricted: <code>auth.uid() = user_id</code>.", card_body_style),
        Spacer(1, 3),
        Paragraph("<b>Indexes:</b> <code>idx_expenses_user_date</code> and <code>idx_expenses_user_category</code> for fast mobile filtering.", card_body_style),
    ]
    s5_right = [
        Paragraph("PostgreSQL Triggers & Resolving the Trap", card_header_style),
        Paragraph("<b>The Email / Localhost Trap:</b> Default Supabase email confirmation redirects to <code>localhost:3000</code>. On mobile, this broke login flow and left <code>auth.uid() = null</code>, causing RLS to reject all expense insertions.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>The Tri-Layer Solution:</b><br/>"
                  "1. <b>Database Trigger (<code>auto_confirm_user</code>):</b> <code>BEFORE INSERT ON auth.users</code> automatically sets <code>email_confirmed_at = now()</code>.<br/>"
                  "2. <b>Profile Trigger (<code>handle_new_user</code>):</b> <code>AFTER INSERT</code> auto-populates <code>public.profiles</code> with default budget.<br/>"
                  "3. <b>Immediate Client Session:</b> <code>signUp()</code> immediately signs in to establish valid JWT token before navigation.", card_body_style),
    ]
    add_standard_slide("4. Database Design & Supabase Cloud Security", s5_left, s5_right)

    # =========================================================================
    # SLIDE 6: Navigation Flow
    # =========================================================================
    s6_left = [
        Paragraph("Application Screen Navigation Map", card_header_style),
        Paragraph("<b>1. Splash Screen (S1):</b> 2s branded entrance. Verifies existing session. Routes to Dashboard if valid JWT, else Login.", card_body_style),
        Paragraph("<b>2. Auth Screens (S2 & S3):</b> Clean Login and Registration with email validation and error feedback banners.", card_body_style),
        Paragraph("<b>3. MainShellScreen:</b> Uses <code>IndexedStack</code> across 4 primary tabs to preserve scroll state and user filters:", card_body_style),
        Paragraph("   • Tab 0: Dashboard (S4) — Allowance Hero, Calendar strip, Feed<br/>"
                  "   • Tab 1: Analytics (S6) — Fl_Chart Daily Trend & Dot Matrix<br/>"
                  "   • Tab 2: Ledger (S8) — Dedicated history with Search & Filter<br/>"
                  "   • Tab 3: Profile (S7) — Theme Switcher, Budget Editor, Fallback", card_body_style),
    ]
    s6_right = [
        Paragraph("Arched Floating Dock & Modal Actions", card_header_style),
        Paragraph("<b>Arched Floating Dock:</b> Handcrafted <code>CustomPainter</code> drawing a continuous cubic Bezier curve that peaks smoothly in the center, framing an elevated 52x52 action button (+).", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>Add/Edit Modal (S5):</b> Tapping '+' pushes a full-screen animated modal for adding transactions. Tapping any existing item opens it in Edit Mode with a deletion safeguard modal.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>Filter Sheet:</b> Search and category bottom sheet for refined filtering across date ranges.", card_body_style),
    ]
    add_standard_slide("5. Application Flow & Screen Navigation", s6_left, s6_right)

    # Function to create screenshot showcase slides
    def add_screenshot_slide(title, img1_path, img2_path, caption1, caption2, explanation_bullets):
        story.append(Paragraph(title, slide_title_style))
        story.append(Spacer(1, 4))
        
        # Images column
        im_col = []
        if os.path.exists(img1_path) and os.path.exists(img2_path):
            im1 = Image(img1_path, width=1.85 * 72, height=4.12 * 72)
            im2 = Image(img2_path, width=1.85 * 72, height=4.12 * 72)
            t_imgs = Table([[
                [im1, Spacer(1, 2), Paragraph(f"<i>{caption1}</i>", ParagraphStyle('Cap1', fontName='Helvetica', fontSize=7.5, alignment=1, textColor=colors.HexColor('#64748B')))],
                [im2, Spacer(1, 2), Paragraph(f"<i>{caption2}</i>", ParagraphStyle('Cap2', fontName='Helvetica', fontSize=7.5, alignment=1, textColor=colors.HexColor('#64748B')))]
            ]], colWidths=[140, 140])
            t_imgs.setStyle(TableStyle([
                ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('LEFTPADDING', (0,0), (-1,-1), 4),
                ('RIGHTPADDING', (0,0), (-1,-1), 4),
                ('TOPPADDING', (0,0), (-1,-1), 0),
                ('BOTTOMPADDING', (0,0), (-1,-1), 0),
            ]))
            im_col = [t_imgs]
        elif os.path.exists(img1_path):
            im1 = Image(img1_path, width=2.0 * 72, height=4.45 * 72)
            im_col = [im1, Spacer(1, 2), Paragraph(f"<i>{caption1}</i>", ParagraphStyle('Cap1', fontName='Helvetica', fontSize=7.5, alignment=1, textColor=colors.HexColor('#64748B')))]

        expl_col = [Paragraph("Visual Design & Implementation Details", card_header_style)]
        for h, b in explanation_bullets:
            expl_col.append(Paragraph(f"<b>• {h}</b> {b}", card_body_style))
            expl_col.append(Spacer(1, 2))

        tbl = Table([[im_col, expl_col]], colWidths=[290, 570])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), colors.HexColor('#F8FAFC')),
            ('BACKGROUND', (1,0), (1,0), colors.white),
            ('BOX', (0,0), (-1,-1), 0.6, colors.HexColor('#CBD5E1')),
            ('INNERGRID', (0,0), (-1,-1), 0.6, colors.HexColor('#E2E8F0')),
            ('TOPPADDING', (0,0), (-1,-1), 10),
            ('BOTTOMPADDING', (0,0), (-1,-1), 10),
            ('LEFTPADDING', (0,0), (-1,-1), 14),
            ('RIGHTPADDING', (0,0), (-1,-1), 14),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        story.append(tbl)
        story.append(PageBreak())

    # =========================================================================
    # SLIDE 7: Showcase — Splash & Dashboard
    # =========================================================================
    add_screenshot_slide(
        "6. UI Showcase: Splash & Dashboard (Editorial Pastel)",
        "screenshots/Screenshot_20261110-025927.png",
        "screenshots/Screenshot_20261110-025806.png",
        "S1: Student Splash Screen",
        "S4: Dashboard (Editorial Pastel)",
        [
            ("Screen S1 — Splash Screen:", "Sets an authentic student tone with handcrafted editorial vector art of a study desk (laptop, semester textbooks, university chai mug). Pre-caches assets and auto-evaluates GoTrue session."),
            ("Editorial Pastel Theme:", "Light mode default built with warm off-white canvas (#FBFBFD), crisp black typography (#141416), and semantic pastel cards."),
            ("Buttercup Yellow Hero Card:", "Displays real-time remaining allowance (Rs. 6,670), percentage consumed gauge (55%), and instant 'Edit Budget' pill dialog."),
            ("Weekly Calendar Strip:", "Interactive horizontal day-picker widget allowing one-tap day filtering."),
            ("Arched Floating Dock:", "Custom-drawn floating navigation bar with continuous cubic Bezier curves and elevated '+' button."),
        ]
    )

    # =========================================================================
    # SLIDE 8: Showcase — Ledger & Daily Spending Trend Chart
    # =========================================================================
    add_screenshot_slide(
        "7. UI Showcase: Transaction Ledger & Spending Analytics",
        "screenshots/Screenshot_20261110-025815.png",
        "screenshots/Screenshot_20261110-025822.png",
        "S4/S8: Grouped Transaction Feed",
        "S6: Daily Outcome by Weekday",
        [
            ("Chronological Feed Grouping:", "Automatically groups expenses under relative date headers ('Yesterday', 'Sunday, Nov 8'). Shows category avatars, notes, and color-coded amounts (emerald for income, ink-black for expense)."),
            ("Tap-to-Edit Interaction:", "Tapping any transaction tile seamlessly navigates into AddEditExpenseScreen with pre-filled parameters and deletion safeguards."),
            ("fl_chart Daily Spending Trend:", "Interactive bar chart automatically aggregating spending across weekdays (Mon-Sun) and calculating daily average burn rate."),
            ("Safe-Pace Budget Indicator Line:", "Dashed horizontal reference line represents safe daily spending pace (Monthly Allowance / 30 days)."),
            ("Spike Highlight:", "Bars crossing the daily threshold light up in bold coral/red to instantly warn students of overspending."),
        ]
    )

    # =========================================================================
    # SLIDE 9: Showcase — Dot Matrix Breakdown & OLED Dark Mode
    # =========================================================================
    add_screenshot_slide(
        "8. UI Showcase: Dot Matrix Breakdown & OLED Dark Mode",
        "screenshots/Screenshot_20261110-030355.png",
        "screenshots/Screenshot_20261110-030421.png",
        "S6: Breakdown & Dot Matrix",
        "S4: Dashboard (OLED Dark Mode)",
        [
            ("Renamed 'Breakdown' Section:", "Replaced generic corporate pie charts with a bespoke tactile circular Dot Matrix chart displaying discrete colored dots representing category shares."),
            ("Dual KPI Summary Cards:", "Side-by-side total income (Rs. 19,000) and total outcome (Rs. 8,330) with mini category status dials."),
            ("OLED Dark Neo-Fintech Mode:", "Engineered for true OLED power savings (#0A0B0E canvas) and late-night study sessions in hostel rooms."),
            ("Electric Volt Lime Accents:", "High-contrast Volt Lime (#D4FF00) accents provide instant readability with zero eye fatigue."),
            ("Instant Runtime Switching:", "Toggle between Editorial Pastel and OLED Dark inside Settings with immediate reactive re-rendering across all widgets."),
        ]
    )

    # =========================================================================
    # SLIDE 10: Local Notification Engine
    # =========================================================================
    s10_left = [
        Paragraph("80% Warning Notification", card_header_style),
        Paragraph("<b>Trigger Condition:</b> Cumulative spent >= 0.80 × Monthly Budget Allowance.", card_body_style),
        Paragraph("<b>Title:</b> '⚠️ Budget Alert: 80% Spent'", card_body_style),
        Paragraph("<b>Body:</b> 'You have spent Rs. 12,000 out of your Rs. 15,000 monthly limit.'", card_body_style),
        Paragraph("<b>Channel:</b> High importance notification banner with vibration.", card_body_style),
        Paragraph("<b>Purpose:</b> Gives students an early-warning signal before the final 10 days of the month to curb non-essential cafeteria and entertainment spending.", card_body_style),
    ]
    s10_right = [
        Paragraph("100% Exceeded Critical Alert", card_header_style),
        Paragraph("<b>Trigger Condition:</b> Cumulative spent >= 1.00 × Monthly Budget Allowance.", card_body_style),
        Paragraph("<b>Title:</b> '🚨 Budget Exceeded!'", card_body_style),
        Paragraph("<b>Body:</b> 'You have crossed your monthly budget limit of Rs. 15,000! Total spent: Rs. 15,350.'", card_body_style),
        Paragraph("<b>Channel:</b> Maximum importance heads-up banner with persistent sound.", card_body_style),
        Paragraph("<b>UI Sync:</b> Turns dashboard health badge from green to red and triggers coral spike bars in the analytics chart.", card_body_style),
        Paragraph("<b>Test Safeguard:</b> Fortified with non-blocking try/catch wrappers so headless test runners never crash.", card_body_style),
    ]
    add_standard_slide("9. Local Budget Threshold Notification Engine", s10_left, s10_right)

    # =========================================================================
    # SLIDE 11: Quality Assurance & Testing
    # =========================================================================
    s11_left = [
        Paragraph("Static Analysis & Build Verification", card_header_style),
        Paragraph("<b>• flutter analyze: 0 Issues</b><br/>"
                  "Ran static analysis across all files in <code>lib/</code> and <code>test/</code>. Verified zero errors, zero warnings, and zero lints with strict null safety.", card_body_style),
        Spacer(1, 6),
        Paragraph("<b>• Standalone Release APK:</b><br/>"
                  "Successfully compiled <b>KharchaBook-v1.0-release.apk</b> (53.7 MB). Code shrinking and icon tree-shaking reduced font assets by 99.5%.", card_body_style),
        Spacer(1, 6),
        Paragraph("<b>• Form Factor Testing:</b><br/>"
                  "Verified on multiple Android form factors (18:9, 19.5:9, 20:9) with full notch and gesture navigation bar SafeArea wrapping.", card_body_style),
    ]
    s11_right = [
        Paragraph("Automated Test Suites (16/16 Passed)", card_header_style),
        Paragraph("<b>1. test/arched_dock_test.dart (2 Tests):</b><br/>"
                  "Validates continuous cubic Bezier curve math and symmetric tab alignment around elevated '+' action button.", card_body_style),
        Paragraph("<b>2. test/dual_theme_test.dart (1 Test):</b><br/>"
                  "Tests runtime switching between Pastel Light and OLED Dark modes and confirms contrast tokens.", card_body_style),
        Paragraph("<b>3. test/widget_test.dart (3 Tests):</b><br/>"
                  "Tests PKR currency formatting, clean initial mock repository state, summary math, and splash boot.", card_body_style),
        Paragraph("<b>4. test/end_to_end_audit_test.dart (6 Tests):</b><br/>"
                  "Full lifecycle audit: Clean Slate Start -> User SignUp -> Transaction CRUD -> Budget Alerts (80% & 100%) -> Category Spending Shares -> Budget Modification.", card_body_style),
    ]
    add_standard_slide("10. Quality Assurance & Verification Results", s11_left, s11_right)

    # =========================================================================
    # SLIDE 12: Technical Challenges & Solutions
    # =========================================================================
    s12_left = [
        Paragraph("Challenge 1: Supabase Email Redirect Trap", card_header_style),
        Paragraph("<b>Problem:</b> Supabase default email confirmation redirected mobile users to localhost:3000, leaving sessions null and blocking RLS expense inserts.<br/>"
                  "<b>Solution:</b> Created PostgreSQL trigger <code>on_auth_user_auto_confirm</code> setting <code>email_confirmed_at = now()</code>, added Android deep links, and hardened <code>signUp()</code> to immediately acquire a valid JWT session.", card_body_style),
        Spacer(1, 6),
        Paragraph("Challenge 2: Foreign Key Integrity Race", card_header_style),
        Paragraph("<b>Problem:</b> Inserting an expense right after signup failed if profile creation trigger had minor async latency.<br/>"
                  "<b>Solution:</b> Added profile existence check and fallback upsert in <code>addExpense()</code> before insertion.", card_body_style),
    ]
    s12_right = [
        Paragraph("Challenge 3: Test Runner Notification Crashes", card_header_style),
        Paragraph("<b>Problem:</b> Automated test runners threw <code>LateInitializationError</code> when calling <code>NotificationService</code> without Android platform channels.<br/>"
                  "<b>Solution:</b> Wrapped all notification methods in non-blocking try/catch handlers, preserving tests and live alerts.", card_body_style),
        Spacer(1, 6),
        Paragraph("Challenge 4: Multi-Theme Vector Scaling", card_header_style),
        Paragraph("<b>Problem:</b> Handcrafted student desk art clipped or distorted across varying phone aspect ratios and dark mode transitions.<br/>"
                  "<b>Solution:</b> Engineered unclipped <code>CustomPainters</code> with dynamic canvas scaling and 2.2px solid ink stroke styling.", card_body_style),
    ]
    add_standard_slide("11. Technical Challenges Faced & Solutions", s12_left, s12_right)

    # =========================================================================
    # SLIDE 13: In-Class Live Demo Checklist
    # =========================================================================
    s13_left = [
        Paragraph("Demo Checklist (Steps 1 – 4)", card_header_style),
        Paragraph("<b>1. App Launch & Session:</b> Launch APK; observe 2s branded splash desk art; demonstrate automatic session routing to dashboard.", card_body_style),
        Paragraph("<b>2. Live Expense Creation:</b> Tap arched dock '+' button; enter PKR 380 for 'Campus Canteen Lunch'; pick 'Cafeteria' category; submit and verify real-time deduction.", card_body_style),
        Paragraph("<b>3. Search & Category Filter:</b> Type 'Lunch' in search bar; tap 'Cafeteria' chip; demonstrate debounced PostgREST querying and grouped feed.", card_body_style),
        Paragraph("<b>4. In-Place Editing & Deletion:</b> Tap existing entry; modify amount from Rs. 380 to Rs. 420; test delete transaction with confirmation safety modal.", card_body_style),
    ]
    s13_right = [
        Paragraph("Demo Checklist (Steps 5 – 8)", card_header_style),
        Paragraph("<b>5. Visual Analytics & Pace Line:</b> Navigate to Analytics tab; toggle 'Daily' vs 'Weekly' views; showcase safe-pace reference line and spike warnings.", card_body_style),
        Paragraph("<b>6. Dot Matrix Breakdown:</b> Inspect tactile circular Dot Matrix chart; review mini category dials for Hostel, Transport, and Food distribution.", card_body_style),
        Paragraph("<b>7. Budget Warning Alert:</b> Lower monthly allowance to test 80% and 100% threshold limits; witness heads-up alert banner fire on Android.", card_body_style),
        Paragraph("<b>8. Theme Switch & Viva Fallback:</b> Switch to OLED Dark Neo-Fintech in Settings; demonstrate on-demand 'Seed Demo Transactions' for offline checking.", card_body_style),
    ]
    add_standard_slide("12. In-Class Live Demonstration Walkthrough", s13_left, s13_right)

    # =========================================================================
    # SLIDE 14: Future Enhancements (Roadmap)
    # =========================================================================
    s14_left = [
        Paragraph("Near-Term Enhancements", card_header_style),
        Paragraph("<b>1. OCR Canteen Receipt Scanner:</b><br/>"
                  "Integrate on-device Google ML Kit text recognition to photograph paper canteen receipts, mess chits, and bookstore bills to auto-extract amount and merchant.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>2. Shared Hostel Expense Splitting:</b><br/>"
                  "Peer-to-peer expense splitting allowing hostel roommates to split grocery, water, and mess bills with automatic balance settlement.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>3. Export Monthly Statements (PDF/CSV):</b><br/>"
                  "Downloadable monthly financial statements with spending graphs for students to share with parents or sponsors.", card_body_style),
    ]
    s14_right = [
        Paragraph("Platform & UX Enhancements", card_header_style),
        Paragraph("<b>4. Biometric App Authentication:</b><br/>"
                  "Integrate Android BiometricPrompt (fingerprint and face unlock) for secure, instantaneous app unlocking without retyping passwords.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>5. Recurring Allowance Scheduling:</b><br/>"
                  "Automatically log monthly pocket-money deposits on the 1st of every month with push reminders to review previous month savings.", card_body_style),
        Spacer(1, 4),
        Paragraph("<b>6. Multi-Currency Support:</b><br/>"
                  "Support for international students studying abroad with automatic exchange rate conversion.", card_body_style),
    ]
    add_standard_slide("13. Future Enhancements & Product Roadmap", s14_left, s14_right)

    # =========================================================================
    # SLIDE 15: Conclusion & Q&A
    # =========================================================================
    s15_left = [
        Paragraph("CONCLUSION & SUMMARY", title_slide_sub),
        Spacer(1, 6),
        Paragraph("KharchaBook: Production-Ready", title_slide_title),
        Spacer(1, 8),
        Paragraph("KharchaBook successfully transforms personal finance tracking for university students into a frictionless, engaging, and proactive experience.", title_slide_desc),
        Spacer(1, 14),
        Paragraph("• 100% of approved proposal features fully realized.<br/>"
                  "• Live cloud PostgreSQL database on Supabase.<br/>"
                  "• Zero-trust Row-Level Security ensuring absolute privacy.<br/>"
                  "• 16 / 16 automated tests passing with zero static analysis errors.<br/>"
                  "• Production release APK ready for deployment on Android devices.",
                  ParagraphStyle('ConcB', parent=title_slide_desc, fontSize=11, leading=17, textColor=colors.HexColor('#E2E8F0'))),
    ]

    s15_right = [
        Paragraph("<b>PROJECT DELIVERABLES & LINKS:</b>", ParagraphStyle('DelLinksH', fontName='Helvetica-Bold', fontSize=12, leading=16, textColor=colors.HexColor('#10B981'))),
        Spacer(1, 10),
        Paragraph("• <b>GitHub Repository:</b><br/><u>https://github.com/D3MONOXXIZZ/kharchabook</u><br/><i>(Clean Git history, README, test suites)</i><br/><br/>"
                  "• <b>Release APK Binary:</b><br/><u>https://github.com/D3MONOXXIZZ/kharchabook/releases/tag/v1.1.0</u><br/><i>(KharchaBook-v1.0-release.apk — 53.7 MB)</i><br/><br/>"
                  "• <b>Supabase Cloud Instance:</b><br/><u>https://lhfbbuxtuytxtykmkfbw.supabase.co</u><br/><i>(PostgreSQL 15 in AWS ap-south-1 Mumbai)</i>",
                  ParagraphStyle('DelLinksB', fontName='Helvetica', fontSize=10, leading=15, textColor=colors.HexColor('#F8FAFC'))),
        Spacer(1, 16),
        Paragraph("<b>Thank You! Questions & Discussion Are Welcome.</b>", ParagraphStyle('TY', fontName='Helvetica-Bold', fontSize=12, leading=16, textColor=colors.HexColor('#60A5FA')))
    ]

    t_s15 = Table([[s15_left, s15_right]], colWidths=[520, 340])
    t_s15.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#0F172A')),
        ('TOPPADDING', (0,0), (-1,-1), 32),
        ('BOTTOMPADDING', (0,0), (-1,-1), 32),
        ('LEFTPADDING', (0,0), (-1,-1), 36),
        ('RIGHTPADDING', (0,0), (-1,-1), 36),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_s15)

    doc.build(story, canvasmaker=SlideCanvas)
    print(f"Successfully generated PDF presentation: {filename}")

if __name__ == "__main__":
    build_pdf_presentation()
