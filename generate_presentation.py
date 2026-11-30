import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation(pptx_path="Assignment4_Project_Presentation_KharchaBook_IT6A.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette Definitions
    BG_DARK = RGBColor(15, 23, 42)      # Slate 900
    BG_CARD_DARK = RGBColor(30, 41, 59) # Slate 800
    BG_LIGHT = RGBColor(248, 250, 252)  # Slate 50
    CARD_LIGHT = RGBColor(255, 255, 255)# White
    CARD_BORDER = RGBColor(226, 232, 240) # Slate 200
    PRIMARY_BLUE = RGBColor(37, 99, 235)# Blue 600
    ACCENT_BLUE = RGBColor(96, 165, 250)# Blue 400
    VOLT_GREEN = RGBColor(16, 185, 129) # Emerald 500
    ALERT_CORAL = RGBColor(239, 68, 68) # Red 500
    TEXT_DARK = RGBColor(15, 23, 42)    # Slate 900
    TEXT_MUTED = RGBColor(100, 116, 139)# Slate 500
    TEXT_WHITE = RGBColor(255, 255, 255)# White

    def add_header(slide, title_text, category_text="BAHRIA UNIVERSITY ISLAMABAD • DEPARTMENT OF COMPUTER SCIENCE • MAD BS-IT 6A"):
        # Top banner category
        tb_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.35))
        tf_cat = tb_cat.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.name = "Segoe UI"
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = PRIMARY_BLUE

        # Slide Main Title
        tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.7), Inches(0.6))
        tf_title = tb_title.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = "Segoe UI"
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_DARK

        # Decorative line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = CARD_BORDER
        line.line.color.rgb = CARD_BORDER

    def add_card(slide, left, top, width, height, bg_color=CARD_LIGHT, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        if border_color:
            card.line.color.rgb = border_color
            card.line.width = Pt(1)
        else:
            card.line.fill.background()
        return card

    # =========================================================================
    # SLIDE 1: Title Slide (Dark Navy Hero)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG_DARK
    bg1.line.fill.background()

    # Category Pill
    pill1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.0), Inches(4.8), Inches(0.45))
    pill1.fill.solid()
    pill1.fill.fore_color.rgb = RGBColor(30, 41, 59)
    pill1.line.color.rgb = PRIMARY_BLUE
    p1 = pill1.text_frame.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    p1.text = "BAHRIA UNIVERSITY ISLAMABAD • CS DEPT"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(10)
    p1.font.bold = True
    p1.font.color.rgb = ACCENT_BLUE

    # Title & Subtitle Box
    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.65), Inches(11.7), Inches(2.6))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    
    p1_sub = tf1.paragraphs[0]
    p1_sub.text = "ASSIGNMENT 4 — FINAL PROJECT PRESENTATION"
    p1_sub.font.name = "Segoe UI"
    p1_sub.font.size = Pt(14)
    p1_sub.font.bold = True
    p1_sub.font.color.rgb = ACCENT_BLUE
    
    p1_title = tf1.add_paragraph()
    p1_title.text = "KharchaBook"
    p1_title.font.name = "Segoe UI"
    p1_title.font.size = Pt(44)
    p1_title.font.bold = True
    p1_title.font.color.rgb = TEXT_WHITE

    p1_desc = tf1.add_paragraph()
    p1_desc.text = "A Tailor-Made Student Expense Manager with Flutter & Supabase Cloud"
    p1_desc.font.name = "Segoe UI"
    p1_desc.font.size = Pt(18)
    p1_desc.font.color.rgb = RGBColor(203, 213, 225)

    # Presenters Card
    c_pres = add_card(s1, Inches(0.8), Inches(4.5), Inches(7.5), Inches(2.2), bg_color=BG_CARD_DARK, border_color=PRIMARY_BLUE)
    tf_p = c_pres.text_frame
    tf_p.word_wrap = True
    tf_p.margin_left = Inches(0.4)
    tf_p.margin_top = Inches(0.3)

    p_ph = tf_p.paragraphs[0]
    p_ph.text = "PROJECT PRESENTERS & GROUP MEMBERS:"
    p_ph.font.name = "Segoe UI"
    p_ph.font.size = Pt(11)
    p_ph.font.bold = True
    p_ph.font.color.rgb = ACCENT_BLUE

    p_p1 = tf_p.add_paragraph()
    p_p1.text = "1. Zain Kashif  |  Enrollment: 01-135232-107  (Lead Developer & Cloud Architect)"
    p_p1.font.name = "Segoe UI"
    p_p1.font.size = Pt(12)
    p_p1.font.bold = True
    p_p1.font.color.rgb = TEXT_WHITE

    p_p2 = tf_p.add_paragraph()
    p_p2.text = "2. Huraira Minhas  |  Enrollment: 01-135232-030  (UI Specialist & QA Engineer)"
    p_p2.font.name = "Segoe UI"
    p_p2.font.size = Pt(12)
    p_p2.font.bold = True
    p_p2.font.color.rgb = TEXT_WHITE

    p_p3 = tf_p.add_paragraph()
    p_p3.text = "Course: Mobile Application Development (MAD) • Class: BS-IT 6A"
    p_p3.font.name = "Segoe UI"
    p_p3.font.size = Pt(11)
    p_p3.font.color.rgb = RGBColor(148, 163, 184)

    # Deliverables Badge Card
    c_del = add_card(s1, Inches(8.6), Inches(4.5), Inches(3.9), Inches(2.2), bg_color=BG_CARD_DARK, border_color=CARD_BORDER)
    tf_d = c_del.text_frame
    tf_d.word_wrap = True
    tf_d.margin_left = Inches(0.3)
    tf_d.margin_top = Inches(0.3)
    
    pd_h = tf_d.paragraphs[0]
    pd_h.text = "DELIVERABLE HIGHLIGHTS:"
    pd_h.font.name = "Segoe UI"
    pd_h.font.size = Pt(11)
    pd_h.font.bold = True
    pd_h.font.color.rgb = VOLT_GREEN

    items = [
        "✔ Complete Flutter UI (8 Screens)",
        "✔ Live Supabase Cloud PostgreSQL",
        "✔ Row-Level Security (RLS) Enforced",
        "✔ 80% & 100% Budget Notifications",
        "✔ Standalone Release APK (53.7 MB)",
        "✔ 16/16 Automated Tests Passed"
    ]
    for it in items:
        pi = tf_d.add_paragraph()
        pi.text = it
        pi.font.name = "Segoe UI"
        pi.font.size = Pt(10)
        pi.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 2: Introduction & Purpose
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "1. Introduction & Purpose of KharchaBook")

    # Card Left: Core Concept
    c_intro1 = add_card(s2, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.3))
    tf_i1 = c_intro1.text_frame
    tf_i1.word_wrap = True
    tf_i1.margin_left = tf_i1.margin_right = Inches(0.35)
    tf_i1.margin_top = Inches(0.35)

    pi_h = tf_i1.paragraphs[0]
    pi_h.text = "The KharchaBook Philosophy"
    pi_h.font.name = "Segoe UI"
    pi_h.font.size = Pt(16)
    pi_h.font.bold = True
    pi_h.font.color.rgb = PRIMARY_BLUE

    points_intro = [
        ("Tailor-Made for University Students:", "Traditional personal finance tools are bloated with stock portfolios, credit cards, mortgages, and tax calculators that mean nothing to undergrads."),
        ("Focus on Fixed Allowance Life:", "Students operate on monthly pocket-money allowances, semester stipends, hostel mess bills, and metro cards. KharchaBook is engineered exclusively around this reality."),
        ("Sub-10-Second Frictionless Entry:", "If logging an expense takes more than 10 seconds, students stop tracking. KharchaBook features numeric hero inputs and one-tap increment chips (+50, +100, +500, +1000)."),
        ("Proactive Warning System:", "Instead of telling you that you are broke at month-end, it alerts you at 80% and 100% threshold consumption before money runs out.")
    ]
    for h, b in points_intro:
        p_h = tf_i1.add_paragraph()
        p_h.text = f"• {h}"
        p_h.font.name = "Segoe UI"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_DARK
        
        p_b = tf_i1.add_paragraph()
        p_b.text = f"   {b}"
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_MUTED

    # Card Right: Key App Highlights
    c_intro2 = add_card(s2, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.3))
    tf_i2 = c_intro2.text_frame
    tf_i2.word_wrap = True
    tf_i2.margin_left = tf_i2.margin_right = Inches(0.35)
    tf_i2.margin_top = Inches(0.35)

    pi2_h = tf_i2.paragraphs[0]
    pi2_h.text = "Key Product Capabilities"
    pi2_h.font.name = "Segoe UI"
    pi2_h.font.size = Pt(16)
    pi2_h.font.bold = True
    pi2_h.font.color.rgb = PRIMARY_BLUE

    capabilities = [
        ("Cloud Sync & Multi-Device:", "PostgreSQL database powered by Supabase with live cloud sync."),
        ("Zero-Trust Data Isolation:", "Strict Row-Level Security (RLS) ensures students only see their own cashflow."),
        ("Editorial Pastel & OLED Dark Themes:", "Comfortable light editorial mode for lecture halls and pitch-black OLED dark mode for night study."),
        ("Tactile Visual Analytics:", "Interactive weekday spending trend charts with safe-pace budget limit indicators and circular Dot Matrix breakdown."),
        ("Real-Time Search & Filters:", "Debounced search across titles, notes, and 9 campus categories."),
        ("Offline & Viva Fallback:", "On-demand demo seeder allows full presentation even without internet.")
    ]
    for h, b in capabilities:
        p_h = tf_i2.add_paragraph()
        p_h.text = f"✔ {h}"
        p_h.font.name = "Segoe UI"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = VOLT_GREEN
        
        p_b = tf_i2.add_paragraph()
        p_b.text = f"   {b}"
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 3: Problem Statement & Objectives
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "2. Problem Statement & Project Objectives")

    # Problem Box (Coral Border)
    c_prob = add_card(s3, Inches(0.8), Inches(1.6), Inches(11.7), Inches(1.8), border_color=ALERT_CORAL)
    tf_pr = c_prob.text_frame
    tf_pr.word_wrap = True
    tf_pr.margin_left = tf_pr.margin_right = Inches(0.35)
    tf_pr.margin_top = Inches(0.2)

    pp_h = tf_pr.paragraphs[0]
    pp_h.text = "THE PROBLEM WE ARE SOLVING:"
    pp_h.font.name = "Segoe UI"
    pp_h.font.size = Pt(12)
    pp_h.font.bold = True
    pp_h.font.color.rgb = ALERT_CORAL

    pp_b = tf_pr.add_paragraph()
    pp_b.text = (
        "Undergraduate university students (day scholars and hostelites alike) face chronic monthly cashflow collapse. "
        "Money received at the 1st of the month mysteriously evaporates by the 20th. Because university transactions occur in "
        "frequent small cash payments (canteen chai, photocopies, rickshaws, lab printouts), students lose track of their daily burn rate. "
        "Generic banking apps fail because they cannot track untagged cash transactions, and commercial budgeting apps are too slow and cluttered."
    )
    pp_b.font.name = "Segoe UI"
    p_b.font.size = Pt(10.5)
    pp_b.font.color.rgb = TEXT_DARK

    # 4 Objective Cards
    objs = [
        ("O1: Frictionless Logging", "Under-10-second expense creation with PKR numeric hero display, quick chips (+50, +100, +500, +1000), 9 student categories, and date selection."),
        ("O2: Visual Analytics", "Real-time fl_chart bar chart highlighting spike days exceeding daily allowance pace, paired with a tactile circular Dot Matrix breakdown."),
        ("O3: Proactive Budget Alerts", "Heads-up system notifications triggered automatically at 80% (Warning) and 100% (Exceeded) allowance consumption to halt overspending."),
        ("O4: Cloud Security & Sync", "Supabase PostgreSQL persistence with Row-Level Security (RLS) guaranteeing absolute student privacy, plus offline viva resilience.")
    ]

    for i, (oh, ob) in enumerate(objs):
        x = Inches(0.8 + i * 3.0)
        c_obj = add_card(s3, x, Inches(3.6), Inches(2.8), Inches(3.3), border_color=PRIMARY_BLUE)
        tf_o = c_obj.text_frame
        tf_o.word_wrap = True
        tf_o.margin_left = tf_o.margin_right = Inches(0.25)
        tf_o.margin_top = Inches(0.25)

        po_h = tf_o.paragraphs[0]
        po_h.text = oh
        po_h.font.name = "Segoe UI"
        po_h.font.size = Pt(12)
        po_h.font.bold = True
        po_h.font.color.rgb = PRIMARY_BLUE

        po_b = tf_o.add_paragraph()
        po_b.text = ob
        po_b.font.name = "Segoe UI"
        po_b.font.size = Pt(9.5)
        po_b.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 4: System Architecture & Tech Stack
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "3. System Architecture & Technical Stack")

    # 4 Layers Horizontal Cards
    layers = [
        ("Presentation Layer", "Flutter 3.x Widgets", "• 8 Feature-Driven Screens\n• Dual Theme (Pastel/Dark)\n• Arched Floating Bottom Dock\n• fl_chart Dynamic Visualizers\n• Custom Unclipped Vector Art"),
        ("State Management", "Provider 6.1.2 (ChangeNotifier)", "• ExpenseProvider (CRUD & Alerts)\n• AuthProvider (Sessions & Profile)\n• Unidirectional Data Flow\n• Scoped Dependency Injection\n• Reactive UI Updates"),
        ("Domain Layer", "Pure Dart Entities & Contracts", "• Expense & Category Models\n• MonthlyBudgetSummary Entity\n• Abstract ExpenseRepository\n• Abstract AuthRepository\n• Zero Database Dependencies"),
        ("Data & Cloud Layer", "Supabase Cloud & PostgREST", "• PostgreSQL 15 (ap-south-1)\n• GoTrue Auth & JWT Sessions\n• Strict Row-Level Security (RLS)\n• Automated Database Triggers\n• Local Notification Engine")
    ]

    for i, (lh, ls, lb) in enumerate(layers):
        x = Inches(0.8 + i * 3.0)
        c_lay = add_card(s4, x, Inches(1.6), Inches(2.8), Inches(3.2), bg_color=CARD_LIGHT, border_color=PRIMARY_BLUE)
        tf_l = c_lay.text_frame
        tf_l.word_wrap = True
        tf_l.margin_left = tf_l.margin_right = Inches(0.2)
        tf_l.margin_top = Inches(0.2)

        pl_h = tf_l.paragraphs[0]
        pl_h.text = lh
        pl_h.font.name = "Segoe UI"
        pl_h.font.size = Pt(12)
        pl_h.font.bold = True
        pl_h.font.color.rgb = PRIMARY_BLUE

        pl_s = tf_l.add_paragraph()
        pl_s.text = ls
        pl_s.font.name = "Segoe UI"
        pl_s.font.size = Pt(10)
        pl_s.font.bold = True
        pl_s.font.color.rgb = TEXT_DARK

        pl_b = tf_l.add_paragraph()
        pl_b.text = lb
        pl_b.font.name = "Segoe UI"
        pl_b.font.size = Pt(9)
        pl_b.font.color.rgb = TEXT_MUTED

    # Bottom Tech Stack Table
    c_tbl = add_card(s4, Inches(0.8), Inches(5.0), Inches(11.7), Inches(1.9))
    tf_t = c_tbl.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_right = Inches(0.3)
    tf_t.margin_top = Inches(0.15)

    pt_h = tf_t.paragraphs[0]
    pt_h.text = "CORE TECHNOLOGIES & LIBRARIES DEPLOYED:"
    pt_h.font.name = "Segoe UI"
    pt_h.font.size = Pt(11)
    pt_h.font.bold = True
    pt_h.font.color.rgb = PRIMARY_BLUE

    pt_row1 = tf_t.add_paragraph()
    pt_row1.text = "• Framework: Flutter 3.x (Dart 3.x)   |   • Backend: Supabase Cloud PostgreSQL 15 (AWS ap-south-1 Mumbai)"
    pt_row1.font.name = "Segoe UI"
    pt_row1.font.size = Pt(10)
    pt_row1.font.bold = True
    pt_row1.font.color.rgb = TEXT_DARK

    pt_row2 = tf_t.add_paragraph()
    pt_row2.text = "• Auth & Security: Supabase GoTrue + JWT Tokens + PostgreSQL Row-Level Security (RLS)"
    pt_row2.font.name = "Segoe UI"
    pt_row2.font.size = Pt(10)
    pt_row2.font.color.rgb = TEXT_MUTED

    pt_row3 = tf_t.add_paragraph()
    pt_row3.text = "• Key Packages: provider (6.1.2), supabase_flutter (2.8.0), fl_chart (0.70.2), flutter_local_notifications (18.0), app_links (6.3.2)"
    pt_row3.font.name = "Segoe UI"
    pt_row3.font.size = Pt(10)
    pt_row3.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 5: Database Architecture & Row-Level Security
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "4. Database Design & Supabase Cloud Security")

    # Schema Cards
    schemas = [
        ("public.categories", "System Pre-Seeded", [
            "id: int4 (Primary Key, Identity)",
            "name: text (NOT NULL)",
            "icon: text, color_hex: text",
            "type: text ('expense' | 'income')",
            "RLS Policy: Public Read (USING true) for all users"
        ]),
        ("public.profiles", "Student Identity & Allowance", [
            "id: uuid (PK, REFERENCES auth.users)",
            "full_name: text, avatar_url: text",
            "monthly_budget: numeric (Default PKR 15,000)",
            "Auto-created via trigger on user signup",
            "RLS Policy: Restricted to auth.uid() = id"
        ]),
        ("public.expenses", "Core Financial Ledger", [
            "id: uuid (PK, default gen_random_uuid())",
            "user_id: uuid (FK -> profiles.id)",
            "category_id: int4 (FK -> categories.id)",
            "title: text, amount: numeric(12,2), date: date",
            "RLS Policy: ALL operations by auth.uid() = user_id"
        ]),
    ]

    for i, (sh, st, sfields) in enumerate(schemas):
        x = Inches(0.8 + i * 4.0)
        c_sch = add_card(s5, x, Inches(1.6), Inches(3.7), Inches(3.3), border_color=PRIMARY_BLUE)
        tf_s = c_sch.text_frame
        tf_s.word_wrap = True
        tf_s.margin_left = tf_s.margin_right = Inches(0.25)
        tf_s.margin_top = Inches(0.25)

        ps_h = tf_s.paragraphs[0]
        ps_h.text = sh
        ps_h.font.name = "Segoe UI"
        ps_h.font.size = Pt(13)
        ps_h.font.bold = True
        ps_h.font.color.rgb = PRIMARY_BLUE

        ps_t = tf_s.add_paragraph()
        ps_t.text = st
        ps_t.font.name = "Segoe UI"
        ps_t.font.size = Pt(10)
        ps_t.font.color.rgb = VOLT_GREEN

        for f in sfields:
            pf = tf_s.add_paragraph()
            pf.text = f"• {f}"
            pf.font.name = "Segoe UI"
            pf.font.size = Pt(9.5)
            pf.font.color.rgb = TEXT_DARK

    # Bottom Trigger Box: The Localhost Trap Solution
    c_trig = add_card(s5, Inches(0.8), Inches(5.1), Inches(11.7), Inches(1.8), bg_color=CARD_LIGHT, border_color=VOLT_GREEN)
    tf_tr = c_trig.text_frame
    tf_tr.word_wrap = True
    tf_tr.margin_left = tf_tr.margin_right = Inches(0.35)
    tf_tr.margin_top = Inches(0.18)

    ptr_h = tf_tr.paragraphs[0]
    ptr_h.text = "KEY CLOUD INNOVATION: RESOLVING THE EMAIL / LOCALHOST REDIRECT TRAP"
    ptr_h.font.name = "Segoe UI"
    ptr_h.font.size = Pt(11)
    ptr_h.font.bold = True
    ptr_h.font.color.rgb = VOLT_GREEN

    ptr_b = tf_tr.add_paragraph()
    ptr_b.text = (
        "Problem: Supabase Cloud default email verification redirects to localhost:3000, leaving mobile users stuck in verification loops with null sessions, blocking RLS expense inserts.\n"
        "Solution: Deployed automated PostgreSQL trigger 'on_auth_user_auto_confirm' setting NEW.email_confirmed_at = COALESCE(NEW.email_confirmed_at, now()). "
        "Coupled with Android custom deep linking (io.supabase.kharchabook://) and instant client-side JWT session acquisition, users are authenticated seamlessly!"
    )
    ptr_b.font.name = "Segoe UI"
    ptr_b.font.size = Pt(9.5)
    ptr_b.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 6: App Navigation Flow & User Journey
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "5. Application Flow & User Journey")

    # Flow Steps
    flows = [
        ("1. Splash (S1)", "2s branded entrance. Auto-checks existing GoTrue session. Routes to Dashboard if valid JWT, else Login."),
        ("2. Auth (S2/S3)", "Login & Register with student email validation. Auto-confirmed on signup; instant JWT session established."),
        ("3. Dashboard (S4)", "Central student hub. Displays Hero Allowance Card, % gauge, Calendar Strip, Quick Category pills, and feed."),
        ("4. Add/Edit (S5)", "Arched dock '+' button launches full modal. Numeric PKR hero, quick increment chips, 9 categories, notes."),
        ("5. Analytics (S6)", "Daily spending trend bar chart vs pace line, safe vs spike indicators, and tactile circular Dot Matrix breakdown."),
        ("6. Ledger & Profile", "Transactions tab (S8) with grouped dates and search; Profile tab (S7) with live theme switcher and budget editor.")
    ]

    for i, (fh, fb) in enumerate(flows):
        x = Inches(0.8 + (i % 3) * 4.0)
        y = Inches(1.6 + (i // 3) * 2.6)
        c_fl = add_card(s6, x, y, Inches(3.7), Inches(2.3), border_color=PRIMARY_BLUE)
        tf_f = c_fl.text_frame
        tf_f.word_wrap = True
        tf_f.margin_left = tf_f.margin_right = Inches(0.25)
        tf_f.margin_top = Inches(0.2)

        pf_h = tf_f.paragraphs[0]
        pf_h.text = fh
        pf_h.font.name = "Segoe UI"
        pf_h.font.size = Pt(13)
        pf_h.font.bold = True
        pf_h.font.color.rgb = PRIMARY_BLUE

        pf_b = tf_f.add_paragraph()
        pf_b.text = fb
        pf_b.font.name = "Segoe UI"
        pf_b.font.size = Pt(10)
        pf_b.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 7: Screenshot Showcase: Splash & Dashboard (Light)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "6. UI Showcase: Splash & Dashboard (Editorial Pastel)")

    # Left Image: Splash Screen
    img_splash = "screenshots/Screenshot_20261110-025927.png"
    if os.path.exists(img_splash):
        s7.shapes.add_picture(img_splash, Inches(0.8), Inches(1.6), Inches(2.4), Inches(5.3))

    # Center Image: Dashboard Screen
    img_dash = "screenshots/Screenshot_20261110-025806.png"
    if os.path.exists(img_dash):
        s7.shapes.add_picture(img_dash, Inches(3.5), Inches(1.6), Inches(2.4), Inches(5.3))

    # Right Card: Explanation
    c_s7 = add_card(s7, Inches(6.2), Inches(1.6), Inches(6.3), Inches(5.3))
    tf_s7 = c_s7.text_frame
    tf_s7.word_wrap = True
    tf_s7.margin_left = tf_s7.margin_right = Inches(0.35)
    tf_s7.margin_top = Inches(0.35)

    ps7_h = tf_s7.paragraphs[0]
    ps7_h.text = "Visual Architecture & Dashboard Features"
    ps7_h.font.name = "Segoe UI"
    ps7_h.font.size = Pt(16)
    ps7_h.font.bold = True
    ps7_h.font.color.rgb = PRIMARY_BLUE

    s7_notes = [
        ("Screen S1 — Splash Screen:", "Features handcrafted editorial vector art of a student study desk (laptop, semester textbooks, university chai mug). Pre-warms assets and automatically routes based on active Supabase GoTrue session."),
        ("Editorial Pastel Theme:", "Light default mode built with warm off-white canvas (#FBFBFD), crisp black typography (#141416), and semantic pastel containers."),
        ("Buttercup Yellow Hero Card:", "Displays real-time remaining allowance (Rs. 6,670), percentage consumed gauge (55%), and instant 'Edit Budget' pill dialog."),
        ("Weekly Calendar Strip:", "Interactive horizontal day-picker widget allowing one-tap day filtering."),
        ("Arched Floating Navigation Dock:", "Bespoke CustomPainter dock using smooth cubic Bezier curves with an elevated 52x52 action button (+).")
    ]
    for h, b in s7_notes:
        p_h = tf_s7.add_paragraph()
        p_h.text = f"• {h}"
        p_h.font.name = "Segoe UI"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_DARK

        p_b = tf_s7.add_paragraph()
        p_b.text = f"   {b}"
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 8: Screenshot Showcase: Ledger & Visual Analytics
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "7. UI Showcase: Transaction Ledger & Spending Analytics")

    # Left Image: Ledger Feed
    img_feed = "screenshots/Screenshot_20261110-025815.png"
    if os.path.exists(img_feed):
        s8.shapes.add_picture(img_feed, Inches(0.8), Inches(1.6), Inches(2.4), Inches(5.3))

    # Center Image: Daily Spending Trend
    img_trend = "screenshots/Screenshot_20261110-025822.png"
    if os.path.exists(img_trend):
        s8.shapes.add_picture(img_trend, Inches(3.5), Inches(1.6), Inches(2.4), Inches(5.3))

    # Right Card: Explanation
    c_s8 = add_card(s8, Inches(6.2), Inches(1.6), Inches(6.3), Inches(5.3))
    tf_s8 = c_s8.text_frame
    tf_s8.word_wrap = True
    tf_s8.margin_left = tf_s8.margin_right = Inches(0.35)
    tf_s8.margin_top = Inches(0.35)

    ps8_h = tf_s8.paragraphs[0]
    ps8_h.text = "Chronological Feed & Dynamic Trend Analytics"
    ps8_h.font.name = "Segoe UI"
    ps8_h.font.size = Pt(16)
    ps8_h.font.bold = True
    ps8_h.font.color.rgb = PRIMARY_BLUE

    s8_notes = [
        ("Screen S4/S8 — Grouped Transaction Feed:", "Automatically groups expenses under relative date headers ('Yesterday', 'Sunday, Nov 8'). Shows category avatars, notes, and color-coded amounts (emerald for income, ink-black for expense)."),
        ("Tap-to-Edit Interaction:", "Tapping any transaction tile seamlessly navigates into AddEditExpenseScreen with pre-filled parameters and deletion safeguards."),
        ("Screen S6 — Daily Spending Trend Bar Chart:", "Built using fl_chart. Automatically aggregates spending across weekdays (Mon-Sun) and calculates daily average burn rate."),
        ("Safe-Pace Budget Indicator Line:", "Dashed horizontal reference line represents safe daily spending pace (Monthly Allowance / 30 days)."),
        ("Spike Detection:", "Bars crossing the daily threshold light up in bold coral/red to instantly warn students of overspending.")
    ]
    for h, b in s8_notes:
        p_h = tf_s8.add_paragraph()
        p_h.text = f"• {h}"
        p_h.font.name = "Segoe UI"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_DARK

        p_b = tf_s8.add_paragraph()
        p_b.text = f"   {b}"
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 9: Screenshot Showcase: Category Breakdown & OLED Dark Mode
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "8. UI Showcase: Dot Matrix Breakdown & OLED Dark Mode")

    # Left Image: Breakdown Light
    img_pie = "screenshots/Screenshot_20261110-030355.png"
    if os.path.exists(img_pie):
        s9.shapes.add_picture(img_pie, Inches(0.8), Inches(1.6), Inches(2.4), Inches(5.3))

    # Center Image: Dark Mode Dashboard
    img_dark = "screenshots/Screenshot_20261110-030421.png"
    if os.path.exists(img_dark):
        s9.shapes.add_picture(img_dark, Inches(3.5), Inches(1.6), Inches(2.4), Inches(5.3))

    # Right Card: Explanation
    c_s9 = add_card(s9, Inches(6.2), Inches(1.6), Inches(6.3), Inches(5.3))
    tf_s9 = c_s9.text_frame
    tf_s9.word_wrap = True
    tf_s9.margin_left = tf_s9.margin_right = Inches(0.35)
    tf_s9.margin_top = Inches(0.35)

    ps9_h = tf_s9.paragraphs[0]
    ps9_h.text = "Tactile Breakdown & Dual-Theme System"
    ps9_h.font.name = "Segoe UI"
    ps9_h.font.size = Pt(16)
    ps9_h.font.bold = True
    ps9_h.font.color.rgb = PRIMARY_BLUE

    s9_notes = [
        ("Renamed 'Breakdown' Section:", "Replaced generic pie charts with a bespoke tactile circular Dot Matrix chart displaying discrete colored dots representing category shares."),
        ("Dual KPI Summary Cards:", "Side-by-side total income (Rs. 19,000) and total outcome (Rs. 8,330) with mini category status dials."),
        ("OLED Dark Neo-Fintech Mode:", "Engineered for true OLED power savings (#0A0B0E canvas) and late-night study sessions in hostel rooms."),
        ("Electric Volt Lime Accents:", "High-contrast Volt Lime (#D4FF00) accents provide instant readability with zero eye fatigue."),
        ("Instant Runtime Switching:", "Toggle between Editorial Pastel and OLED Dark inside Settings with immediate reactive re-rendering across all widgets.")
    ]
    for h, b in s9_notes:
        p_h = tf_s9.add_paragraph()
        p_h.text = f"• {h}"
        p_h.font.name = "Segoe UI"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_DARK

        p_b = tf_s9.add_paragraph()
        p_b.text = f"   {b}"
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 10: Notification Engine & Budget Control
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "9. Local Budget Threshold Notification Engine")

    # Card Left: 80% Warning
    c_w = add_card(s10, Inches(0.8), Inches(1.6), Inches(5.6), Inches(3.2), border_color=PRIMARY_BLUE)
    tf_w = c_w.text_frame
    tf_w.word_wrap = True
    tf_w.margin_left = tf_w.margin_right = Inches(0.35)
    tf_w.margin_top = Inches(0.25)

    pw_h = tf_w.paragraphs[0]
    pw_h.text = "⚠️ 80% WARNING THRESHOLD NOTIFICATION"
    pw_h.font.name = "Segoe UI"
    pw_h.font.size = Pt(13)
    pw_h.font.bold = True
    pw_h.font.color.rgb = PRIMARY_BLUE

    pw_b = tf_w.add_paragraph()
    pw_b.text = (
        "• Trigger Condition: Spent >= 0.80 × Monthly Budget Allowance\n"
        "• Notification Title: '⚠️ Budget Alert: 80% Spent'\n"
        "• Body Message: 'You have spent Rs. 12,000 out of your Rs. 15,000 monthly limit.'\n"
        "• Channel Priority: High importance notification banner with vibration.\n"
        "• Purpose: Gives students an early-warning signal before the final 10 days of the month to curb non-essential cafeteria and entertainment spending."
    )
    pw_b.font.name = "Segoe UI"
    pw_b.font.size = Pt(10.5)
    pw_b.font.color.rgb = TEXT_DARK

    # Card Right: 100% Exceeded
    c_e = add_card(s10, Inches(6.8), Inches(1.6), Inches(5.7), Inches(3.2), border_color=ALERT_CORAL)
    tf_e = c_e.text_frame
    tf_e.word_wrap = True
    tf_e.margin_left = tf_e.margin_right = Inches(0.35)
    tf_e.margin_top = Inches(0.25)

    pe_h = tf_e.paragraphs[0]
    pe_h.text = "🚨 100% BUDGET EXCEEDED CRITICAL NOTIFICATION"
    pe_h.font.name = "Segoe UI"
    pe_h.font.size = Pt(13)
    pe_h.font.bold = True
    pe_h.font.color.rgb = ALERT_CORAL

    pe_b = tf_e.add_paragraph()
    pe_b.text = (
        "• Trigger Condition: Spent >= 1.00 × Monthly Budget Allowance\n"
        "• Notification Title: '🚨 Budget Exceeded!'\n"
        "• Body Message: 'You have crossed your monthly budget limit of Rs. 15,000! Total spent: Rs. 15,350.'\n"
        "• Channel Priority: Maximum importance heads-up banner with persistent sound.\n"
        "• UI Synchronization: Turns dashboard health badge from green to red and triggers coral spike bars in the analytics chart."
    )
    pe_b.font.name = "Segoe UI"
    pe_b.font.size = Pt(10.5)
    pe_b.font.color.rgb = TEXT_DARK

    # Bottom Implementation Note
    c_nimp = add_card(s10, Inches(0.8), Inches(5.1), Inches(11.7), Inches(1.8))
    tf_ni = c_nimp.text_frame
    tf_ni.word_wrap = True
    tf_ni.margin_left = tf_ni.margin_right = Inches(0.35)
    tf_ni.margin_top = Inches(0.18)

    pni_h = tf_ni.paragraphs[0]
    pni_h.text = "ARCHITECTURAL RESILIENCE & TEST HARNESS SAFEGUARDS:"
    pni_h.font.name = "Segoe UI"
    pni_h.font.size = Pt(11)
    pni_h.font.bold = True
    pni_h.font.color.rgb = VOLT_GREEN

    pni_b = tf_ni.add_paragraph()
    pni_b.text = (
        "All notification dispatch methods in NotificationService are fortified with non-blocking try/catch wrappers. "
        "In headless test runners or on user devices where notification permissions have not yet been granted, "
        "the application gracefully degrades without throwing LateInitializationError or interrupting user expense logging."
    )
    pni_b.font.name = "Segoe UI"
    pni_b.font.size = Pt(10)
    pni_b.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 11: Quality Assurance & Testing
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "10. Quality Assurance & Verification Results")

    # 3 Stat Cards
    stats = [
        ("0 Issues", "STATIC ANALYSIS", "flutter analyze completed with zero warnings, zero errors, and zero lint issues. Strict null-safety enforced."),
        ("16 / 16 Passed", "AUTOMATED TEST SUITE", "flutter test passed 100% of all unit, widget, and end-to-end audit test cases across 3 specialized suites."),
        ("53.7 MB Release APK", "PRODUCTION BINARY", "Compiled with code shrinking, icon tree-shaking (99.5% reduction), and universal Android ABI compatibility.")
    ]

    for i, (sv, sh, sb) in enumerate(stats):
        x = Inches(0.8 + i * 4.0)
        c_st = add_card(s11, x, Inches(1.6), Inches(3.7), Inches(2.2), border_color=PRIMARY_BLUE)
        tf_s = c_st.text_frame
        tf_s.word_wrap = True
        tf_s.margin_left = tf_s.margin_right = Inches(0.25)
        tf_s.margin_top = Inches(0.2)

        ps_v = tf_s.paragraphs[0]
        ps_v.text = sv
        ps_v.font.name = "Segoe UI"
        ps_v.font.size = Pt(22)
        ps_v.font.bold = True
        ps_v.font.color.rgb = PRIMARY_BLUE

        ps_h = tf_s.add_paragraph()
        ps_h.text = sh
        ps_h.font.name = "Segoe UI"
        ps_h.font.size = Pt(10)
        ps_h.font.bold = True
        ps_h.font.color.rgb = VOLT_GREEN

        ps_b = tf_s.add_paragraph()
        ps_b.text = sb
        ps_b.font.name = "Segoe UI"
        ps_b.font.size = Pt(9.5)
        ps_b.font.color.rgb = TEXT_MUTED

    # Test Suite Breakdown Card
    c_tbr = add_card(s11, Inches(0.8), Inches(4.1), Inches(11.7), Inches(2.8))
    tf_tb = c_tbr.text_frame
    tf_tb.word_wrap = True
    tf_tb.margin_left = tf_tb.margin_right = Inches(0.35)
    tf_tb.margin_top = Inches(0.2)

    ptb_h = tf_tb.paragraphs[0]
    ptb_h.text = "AUTOMATED TEST SUITES BREAKDOWN (flutter test):"
    ptb_h.font.name = "Segoe UI"
    ptb_h.font.size = Pt(12)
    ptb_h.font.bold = True
    ptb_h.font.color.rgb = PRIMARY_BLUE

    t_suites = [
        ("test/arched_dock_test.dart (2 Tests):", "Verifies smooth continuous cubic Bezier curve math and symmetric 4-tab alignment around elevated '+' action button."),
        ("test/dual_theme_test.dart (1 Test):", "Tests theme switching between Editorial Pastel Light and OLED Dark Neo-Fintech and verifies palette token integrity."),
        ("test/widget_test.dart (3 Tests):", "Tests PKR currency formatting, clean initial mock repository state, summary computations, and splash screen boot."),
        ("test/end_to_end_audit_test.dart (6 Tests):", "Full end-to-end lifecycle verification: Clean Slate Start -> User SignUp -> Transaction CRUD -> Budget Threshold Alerts (80% & 100%) -> Category Spending Shares -> Budget Modification.")
    ]
    for th, tb in t_suites:
        p_th = tf_tb.add_paragraph()
        p_th.text = f"✔ {th} {tb}"
        p_th.font.name = "Segoe UI"
        p_th.font.size = Pt(10)
        p_th.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 12: Challenges Faced & Engineering Solutions
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "11. Technical Challenges Faced & Solutions")

    challenges = [
        (
            "Challenge 1: Supabase Email Redirect Trap",
            "Supabase default email verification sent mobile users to localhost:3000, leaving them unauthenticated and unable to insert data due to RLS policies.",
            "Solution:",
            "Created PostgreSQL trigger on_auth_user_auto_confirm setting email_confirmed_at = now(), added Android deep linking intent filters, and hardened client auth repository to immediately acquire a valid JWT session."
        ),
        (
            "Challenge 2: Foreign Key Constraint Delay",
            "Inserting an expense immediately after user registration failed if the asynchronous profile creation trigger experienced network latency.",
            "Solution:",
            "Implemented an existence safeguard in SupabaseExpenseRepository.addExpense() that verifies and upserts the profile row prior to expense insertion, guaranteeing FK integrity."
        ),
        (
            "Challenge 3: Test Runner Notification Crashes",
            "Automated test suites failed with LateInitializationError when calling NotificationService without active Android platform channels.",
            "Solution:",
            "Wrapped all notification dispatch routines in non-blocking try/catch handlers, allowing tests to run flawlessly while preserving native heads-up alerts on real hardware."
        ),
        (
            "Challenge 4: Multi-Theme Custom Vector Scaling",
            "Handcrafted student desk and budget illustrations clipped or distorted across varying phone aspect ratios and dark mode transitions.",
            "Solution:",
            "Engineered unclipped CustomPainters with dynamic canvas scaling, theme-aware semantic color tokens, and 2.2px solid stroke ink styling."
        )
    ]

    for i, (ch, cb, sh, sb) in enumerate(challenges):
        x = Inches(0.8 + (i % 2) * 5.95)
        y = Inches(1.6 + (i // 2) * 2.65)
        c_ch = add_card(s12, x, y, Inches(5.75), Inches(2.45), border_color=PRIMARY_BLUE)
        tf_c = c_ch.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = tf_c.margin_right = Inches(0.25)
        tf_c.margin_top = Inches(0.2)

        pc_h = tf_c.paragraphs[0]
        pc_h.text = ch
        pc_h.font.name = "Segoe UI"
        pc_h.font.size = Pt(11)
        pc_h.font.bold = True
        pc_h.font.color.rgb = ALERT_CORAL

        pc_b = tf_c.add_paragraph()
        pc_b.text = cb
        pc_b.font.name = "Segoe UI"
        pc_b.font.size = Pt(9.5)
        pc_b.font.color.rgb = TEXT_DARK

        ps_h = tf_c.add_paragraph()
        ps_h.text = f"{sh} {sb}"
        ps_h.font.name = "Segoe UI"
        ps_h.font.size = Pt(9.5)
        ps_h.font.bold = True
        ps_h.font.color.rgb = VOLT_GREEN

    # =========================================================================
    # SLIDE 13: Live In-Class Demo Walkthrough
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "12. In-Class Live Demonstration Walkthrough")

    demo_steps = [
        ("Step 1: Launch & Session Evaluation", "Open release APK; observe 2-second branded splash with student desk illustration; demonstrate auto-login using existing credentials."),
        ("Step 2: Live Transaction Creation (CREATE)", "Tap arched dock elevated '+' button; enter PKR 380 for 'Campus Canteen Lunch'; pick 'Cafeteria & Food' category; submit and verify instant allowance deduction."),
        ("Step 3: Multi-Criteria Search & Filter (READ)", "Type 'Lunch' in top search bar; filter by 'Cafeteria' chip; demonstrate fast debounced PostgREST querying and grouped daily feed."),
        ("Step 4: In-Place Editing & Deletion (UPDATE & DELETE)", "Tap existing entry; modify amount from Rs. 380 to Rs. 420; test delete transaction with confirmation safety modal."),
        ("Step 5: Visual Analytics & Safe-Pace Line", "Navigate to Analytics tab; switch between 'Daily' and 'Weekly' views; showcase safe-pace reference line and spike warnings."),
        ("Step 6: Dot Matrix Category Breakdown", "Inspect tactile circular Dot Matrix chart; review mini category dials for Hostel, Transport, and Food distribution."),
        ("Step 7: Budget Warning Notification Trigger", "Lower monthly allowance to test 80% and 100% threshold limits; witness heads-up alert banner fire on Android."),
        ("Step 8: Live Theme Switch & Viva Fallback", "Switch from Editorial Pastel to OLED Dark Neo-Fintech in Settings; demonstrate on-demand 'Seed Demo Transactions' for offline checking.")
    ]

    for i, (dh, db) in enumerate(demo_steps):
        x = Inches(0.8 + (i % 2) * 5.95)
        y = Inches(1.6 + (i // 2) * 1.3)
        c_dm = add_card(s13, x, y, Inches(5.75), Inches(1.15), border_color=PRIMARY_BLUE)
        tf_m = c_dm.text_frame
        tf_m.word_wrap = True
        tf_m.margin_left = tf_m.margin_right = Inches(0.2)
        tf_m.margin_top = Inches(0.12)

        pm_h = tf_m.paragraphs[0]
        pm_h.text = dh
        pm_h.font.name = "Segoe UI"
        pm_h.font.size = Pt(11)
        pm_h.font.bold = True
        pm_h.font.color.rgb = PRIMARY_BLUE

        pm_b = tf_m.add_paragraph()
        pm_b.text = db
        pm_b.font.name = "Segoe UI"
        pm_b.font.size = Pt(9)
        pm_b.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 14: Future Enhancements (Roadmap)
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "13. Future Enhancements & Product Roadmap")

    roadmap = [
        ("1. OCR Canteen Receipt Scanner", "Integrate on-device Google ML Kit to take photos of paper canteen receipts, mess bills, and bookstore chits to automatically extract amounts and categories."),
        ("2. Shared Hostel Expense Splitting", "Add peer-to-peer expense splitting allowing roommates to share hostel mess, grocery, and utility costs with automatic settlement calculations."),
        ("3. Export Monthly Statements (PDF/CSV)", "Generate downloadable monthly financial summary reports with spending breakdown charts for students to share with parents or sponsors."),
        ("4. Biometric Authentication", "Add Android BiometricPrompt (fingerprint and face unlock) for faster local app unlocking without requiring password entry on every session."),
        ("5. Recurring Allowance Scheduling", "Automatically reset and log monthly allowance deposits on the 1st of every month with push reminder to review previous month savings.")
    ]

    for i, (rh, rb) in enumerate(roadmap):
        y = Inches(1.6 + i * 1.05)
        c_rd = add_card(s14, Inches(0.8), y, Inches(11.7), Inches(0.95), border_color=PRIMARY_BLUE)
        tf_r = c_rd.text_frame
        tf_r.word_wrap = True
        tf_r.margin_left = tf_r.margin_right = Inches(0.3)
        tf_r.margin_top = Inches(0.12)

        pr_h = tf_r.paragraphs[0]
        pr_h.text = rh
        pr_h.font.name = "Segoe UI"
        pr_h.font.size = Pt(11.5)
        pr_h.font.bold = True
        pr_h.font.color.rgb = PRIMARY_BLUE

        pr_b = tf_r.add_paragraph()
        pr_b.text = rb
        pr_b.font.name = "Segoe UI"
        pr_b.font.size = Pt(9.5)
        pr_b.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 15: Conclusion & Q&A (Dark Navy Closing)
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    bg15 = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg15.fill.solid()
    bg15.fill.fore_color.rgb = BG_DARK
    bg15.line.fill.background()

    # Title & Conclusion Text
    tb15 = s15.shapes.add_textbox(Inches(0.8), Inches(1.0), Inches(11.7), Inches(2.2))
    tf15 = tb15.text_frame
    tf15.word_wrap = True

    p15_sub = tf15.paragraphs[0]
    p15_sub.text = "CONCLUSION & SUMMARY OF ACCOMPLISHMENTS"
    p15_sub.font.name = "Segoe UI"
    p15_sub.font.size = Pt(13)
    p15_sub.font.bold = True
    p15_sub.font.color.rgb = ACCENT_BLUE

    p15_t = tf15.add_paragraph()
    p15_t.text = "KharchaBook: Ready for Daily Student Life"
    p15_t.font.name = "Segoe UI"
    p15_t.font.size = Pt(36)
    p15_t.font.bold = True
    p15_t.font.color.rgb = TEXT_WHITE

    p15_d = tf15.add_paragraph()
    p15_d.text = (
        "KharchaBook successfully transforms personal finance tracking for university students into a frictionless, engaging, and "
        "proactive experience. With 100% of the approved proposal features implemented, verified cloud persistence on Supabase, "
        "and zero static analysis errors, the project is fully production-ready."
    )
    p15_d.font.name = "Segoe UI"
    p15_d.font.size = Pt(14)
    p15_d.font.color.rgb = RGBColor(203, 213, 225)

    # Deliverables & Links Table Card
    c_links = add_card(s15, Inches(0.8), Inches(3.6), Inches(11.7), Inches(1.8), bg_color=BG_CARD_DARK, border_color=PRIMARY_BLUE)
    tf_lk = c_links.text_frame
    tf_lk.word_wrap = True
    tf_lk.margin_left = tf_lk.margin_right = Inches(0.4)
    tf_lk.margin_top = Inches(0.2)

    plk_h = tf_lk.paragraphs[0]
    plk_h.text = "OFFICIAL PROJECT DELIVERABLES & ACCESS REPOSITORIES:"
    plk_h.font.name = "Segoe UI"
    plk_h.font.size = Pt(11)
    plk_h.font.bold = True
    plk_h.font.color.rgb = VOLT_GREEN

    links_list = [
        ("GitHub Repository:", "https://github.com/D3MONOXXIZZ/kharchabook (Full source code, tests & docs)"),
        ("Release Binary (APK):", "https://github.com/D3MONOXXIZZ/kharchabook/releases/tag/v1.1.0 (KharchaBook-v1.0-release.apk)"),
        ("Supabase Cloud Instance:", "https://lhfbbuxtuytxtykmkfbw.supabase.co (PostgreSQL 15 in AWS ap-south-1)"),
    ]
    for lh, lb in links_list:
        p_l = tf_lk.add_paragraph()
        p_l.text = f"• {lh}  {lb}"
        p_l.font.name = "Segoe UI"
        p_l.font.size = Pt(10)
        p_l.font.color.rgb = TEXT_WHITE

    # Thank You & Q&A Box
    tb_ty = s15.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(11.7), Inches(1.2))
    tf_ty = tb_ty.text_frame
    tf_ty.word_wrap = True
    
    pty = tf_ty.paragraphs[0]
    pty.alignment = PP_ALIGN.CENTER
    pty.text = "Thank You! Questions & Discussion Are Welcome."
    pty.font.name = "Segoe UI"
    pty.font.size = Pt(22)
    pty.font.bold = True
    pty.font.color.rgb = ACCENT_BLUE

    prs.save(pptx_path)
    print(f"Successfully generated PowerPoint presentation: {pptx_path}")

if __name__ == "__main__":
    create_presentation()
