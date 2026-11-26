import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_2min_presentation():
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    COLOR_BG = RGBColor(248, 249, 250)         # Soft clean grey
    COLOR_PRIMARY = RGBColor(255, 63, 108)      # Myntra Pink (#ff3f6c)
    COLOR_DARK = RGBColor(40, 44, 63)          # Dark Charcoal (#282c3f)
    COLOR_MUTED = RGBColor(105, 110, 121)      # Slate Grey (#696e79)
    COLOR_WHITE = RGBColor(255, 255, 255)
    COLOR_BORDER = RGBColor(226, 232, 240)
    COLOR_DARK_HERO = RGBColor(26, 30, 45)

    def add_bg(slide, color=COLOR_BG):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        return shape

    def add_header(slide, title_text, tag_text="2-MINUTE EVALUATION PRESENTATION"):
        # Top Accent Stripe
        top_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.1))
        top_line.fill.solid()
        top_line.fill.fore_color.rgb = COLOR_PRIMARY
        top_line.line.fill.background()

        # Tag
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11), Inches(0.35))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = tag_text.upper()
        p_tag.font.size = Pt(11)
        p_tag.font.bold = True
        p_tag.font.color.rgb = COLOR_PRIMARY

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.5), Inches(0.7))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(28)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_DARK

        # Footer
        ft_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.3))
        tf_ft = ft_box.text_frame
        tf_ft.margin_left = tf_ft.margin_top = tf_ft.margin_right = tf_ft.margin_bottom = 0
        p_ft = tf_ft.paragraphs[0]
        p_ft.text = "Myntra Clone | HTML5 • CSS3 • Bootstrap 5 | Netlify: myntrclon.netlify.app"
        p_ft.font.size = Pt(10)
        p_ft.font.color.rgb = COLOR_MUTED

    def add_card(slide, left, top, width, height, bg_color=COLOR_WHITE, border_color=COLOR_BORDER):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(1)
        else:
            shape.line.fill.background()
        return shape

    # =========================================================================
    # SLIDE 1: Title & 30-Second Elevator Pitch
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1, COLOR_DARK_HERO)

    top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.12))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = COLOR_PRIMARY
    top_bar.line.fill.background()

    # Pill
    pill = add_card(s1, Inches(0.9), Inches(1.2), Inches(3.2), Inches(0.45), COLOR_PRIMARY, None)
    pill_tf = pill.text_frame
    pill_tf.margin_top = Inches(0.08)
    p_pill = pill_tf.paragraphs[0]
    p_pill.text = "2-MINUTE LIGHTNING PITCH"
    p_pill.font.size = Pt(11)
    p_pill.font.bold = True
    p_pill.font.color.rgb = COLOR_WHITE
    p_pill.alignment = PP_ALIGN.CENTER

    # Main Title
    tbox = s1.shapes.add_textbox(Inches(0.9), Inches(1.9), Inches(11.5), Inches(1.8))
    tf = tbox.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = "Myntra Clone Frontend"
    p1.font.size = Pt(46)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_WHITE

    p2 = tf.add_paragraph()
    p2.text = "Built Strictly with HTML5, CSS3, and Bootstrap 5 • Deployed Live on Netlify"
    p2.font.size = Pt(20)
    p2.font.color.rgb = RGBColor(210, 215, 225)
    p2.space_before = Pt(10)

    # 4 Quick Spec Badges
    specs = [
        ("Tech Stack", "HTML5 + CSS3 + Bootstrap 5.3"),
        ("UI Components", "Carousel, Badges, Modals, Toasts"),
        ("Responsive Grid", "Mobile, Tablet & Desktop Optimized"),
        ("Live Deployment", "myntrclon.netlify.app")
    ]
    card_w = Inches(2.76)
    card_h = Inches(1.5)
    start_x = Inches(0.9)
    gap = Inches(0.18)

    for i, (k, v) in enumerate(specs):
        cx = start_x + i * (card_w + gap)
        c = add_card(s1, cx, Inches(4.7), card_w, card_h, RGBColor(38, 43, 62), RGBColor(55, 62, 88))
        ctf = c.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.2)
        ctf.margin_left = ctf.margin_right = Inches(0.2)
        
        pk = ctf.paragraphs[0]
        pk.text = k.upper()
        pk.font.size = Pt(10)
        pk.font.bold = True
        pk.font.color.rgb = COLOR_PRIMARY
        
        pv = ctf.add_paragraph()
        pv.text = v
        pv.font.size = Pt(12)
        pv.font.color.rgb = COLOR_WHITE
        pv.space_before = Pt(6)

    # =========================================================================
    # SLIDE 2: Core Features & User Journey
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2)
    add_header(s2, "Key Features & Implemented Pages")

    features = [
        ("1. Storefront (index.html)", "Sticky responsive navbar with badge counters, automated Bootstrap 5 hero carousel, category filter pills, real-time live search, and a 24-product catalog."),
        ("2. Product Detail (product.html)", "Clean 2-column layout, high-res previews, interactive S/M/L/XL size selector, delivery pincode checker, and full product specifications."),
        ("3. My Wishlist (wishlist.html)", "Dedicated favorites gallery showing saved items, one-click 'Move to Bag' migration, and remove controls."),
        ("4. Shopping Bag (bag.html)", "Interactive quantity adjusters (+ / -), automatic order summary calculation (Total MRP, Discounts, Free Delivery), and order placement confirmation modal.")
    ]

    for i, (title, desc) in enumerate(features):
        col = i % 2
        row = i // 2
        cx = Inches(0.8) + col * Inches(5.95)
        cy = Inches(1.7) + row * Inches(2.55)
        card = add_card(s2, cx, cy, Inches(5.75), Inches(2.35), COLOR_WHITE, COLOR_BORDER)
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = Inches(0.3)
        ctf.margin_top = Inches(0.25)
        
        p = ctf.paragraphs[0]
        p.text = "🛍️ " + title
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY
        
        p_d = ctf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(12.5)
        p_d.font.color.rgb = COLOR_DARK
        p_d.space_before = Pt(8)

    # =========================================================================
    # SLIDE 3: Bootstrap 5 Engineering Highlights
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3)
    add_header(s3, "Bootstrap 5 Components & Styling Excellence")

    bs_cards = [
        ("Responsive Grid System", "Engineered with Bootstrap 12-column grid (col-6 col-md-4 col-lg-3) providing flawless adaptability across mobile, tablet, and ultra-wide screens."),
        ("Carousel & Navigation", "Leveraged Bootstrap Carousel with touch swipe, indicators, and auto-rotation alongside a sticky-top navbar with search input groups."),
        ("Interactive Modals & Toasts", "Integrated Bootstrap Modal for instantaneous size selection and Bootstrap Toast for non-intrusive 'Added to Bag' alerts."),
        ("Utility-First Polishing", "Custom CSS variables (--myntra-pink: #ff3f6c) layered seamlessly with Bootstrap utilities for authentic Myntra brand look and feel.")
    ]

    for i, (title, desc) in enumerate(bs_cards):
        col = i % 2
        row = i // 2
        cx = Inches(0.8) + col * Inches(5.95)
        cy = Inches(1.7) + row * Inches(2.55)
        card = add_card(s3, cx, cy, Inches(5.75), Inches(2.35), COLOR_WHITE, COLOR_BORDER)
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = Inches(0.3)
        ctf.margin_top = Inches(0.25)
        
        p = ctf.paragraphs[0]
        p.text = "⚡ " + title
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK
        
        p_d = ctf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(12.5)
        p_d.font.color.rgb = COLOR_MUTED
        p_d.space_before = Pt(8)

    # =========================================================================
    # SLIDE 4: Timed 2-Minute Demo Script (For the Presenter)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4)
    add_header(s4, "2-Minute Judge Demo Walkthrough (Timed Script)")

    demo_timeline = [
        ("0:00 - 0:30", "Homepage & Carousel", "Show the live site (myntrclon.netlify.app), point out the sticky navbar, festive carousel, and responsive grid."),
        ("0:30 - 1:00", "Instant Filter & Search", "Click 'Men' or 'Women' filter pills, type 'Nike' in search bar to show sub-second client-side filtering."),
        ("1:00 - 1:30", "Size Modal & Bag Counter", "Click 'Add to Bag', pick size in the Bootstrap Modal, show the real-time navbar badge update and Toast alert."),
        ("1:30 - 2:00", "Bag Checkout & Conclusion", "Open bag.html, demonstrate dynamic price calculation (-Rs. 500 coupon), click 'Place Order' for the success modal.")
    ]

    for i, (time_slot, title, speech) in enumerate(demo_timeline):
        cy = Inches(1.7) + i * Inches(1.25)
        card = add_card(s4, Inches(0.8), cy, Inches(11.733), Inches(1.1), COLOR_WHITE, COLOR_BORDER)
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = Inches(0.3)
        ctf.margin_top = Inches(0.18)

        p = ctf.paragraphs[0]
        p.text = f"⏱️ [{time_slot}]  {title}"
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY

        p_s = ctf.add_paragraph()
        p_s.text = "Action & Speaking: " + speech
        p_s.font.size = Pt(12)
        p_s.font.color.rgb = COLOR_DARK
        p_s.space_before = Pt(3)

    # =========================================================================
    # SLIDE 5: Live Links & Conclusion
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5, COLOR_DARK_HERO)

    top_bar5 = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.12))
    top_bar5.fill.solid()
    top_bar5.fill.fore_color.rgb = COLOR_PRIMARY
    top_bar5.line.fill.background()

    # Title
    tbox5 = s5.shapes.add_textbox(Inches(0.9), Inches(1.0), Inches(11.5), Inches(1.0))
    tf5 = tbox5.text_frame
    tf5.word_wrap = True
    p5 = tf5.paragraphs[0]
    p5.text = "Live Deployment & Verification"
    p5.font.size = Pt(36)
    p5.font.bold = True
    p5.font.color.rgb = COLOR_WHITE

    # 2 Big Cards
    # Left: Netlify
    c_net = add_card(s5, Inches(0.9), Inches(2.2), Inches(5.6), Inches(3.2), RGBColor(38, 43, 62), RGBColor(55, 62, 88))
    ctf_net = c_net.text_frame
    ctf_net.word_wrap = True
    ctf_net.margin_top = Inches(0.3)
    ctf_net.margin_left = Inches(0.3)
    
    pn1 = ctf_net.paragraphs[0]
    pn1.text = "🚀 NETLIFY LIVE DEPLOYMENT"
    pn1.font.size = Pt(14)
    pn1.font.bold = True
    pn1.font.color.rgb = COLOR_PRIMARY

    pn2 = ctf_net.add_paragraph()
    pn2.text = "https://myntrclon.netlify.app"
    pn2.font.size = Pt(16)
    pn2.font.bold = True
    pn2.font.color.rgb = COLOR_WHITE
    pn2.space_before = Pt(10)

    pn3 = ctf_net.add_paragraph()
    pn3.text = "• 100% Static HTML/CSS/Bootstrap\n• Zero server downtime or sleep lag\n• Automatic continuous integration"
    pn3.font.size = Pt(12)
    pn3.font.color.rgb = RGBColor(200, 205, 215)
    pn3.space_before = Pt(10)

    # Right: GitHub
    c_git = add_card(s5, Inches(6.8), Inches(2.2), Inches(5.6), Inches(3.2), RGBColor(38, 43, 62), RGBColor(55, 62, 88))
    ctf_git = c_git.text_frame
    ctf_git.word_wrap = True
    ctf_git.margin_top = Inches(0.3)
    ctf_git.margin_left = Inches(0.3)
    
    pg1 = ctf_git.paragraphs[0]
    pg1.text = "📁 GITHUB REPOSITORY"
    pg1.font.size = Pt(14)
    pg1.font.bold = True
    pg1.font.color.rgb = COLOR_PRIMARY

    pg2 = ctf_git.add_paragraph()
    pg2.text = "github.com/Abhimancoder/Myntra-clone---assignment-3"
    pg2.font.size = Pt(14)
    pg2.font.bold = True
    pg2.font.color.rgb = COLOR_WHITE
    pg2.space_before = Pt(10)

    pg3 = ctf_git.add_paragraph()
    pg3.text = "• Fully open-source code\n• Clean modular architecture\n• Branch main connected to Netlify webhook"
    pg3.font.size = Pt(12)
    pg3.font.color.rgb = RGBColor(200, 205, 215)
    pg3.space_before = Pt(10)

    # Thank you bar
    thx = add_card(s5, Inches(0.9), Inches(5.7), Inches(11.533), Inches(1.1), RGBColor(48, 54, 76), None)
    thx_tf = thx.text_frame
    thx_tf.margin_top = Inches(0.2)
    p_thx = thx_tf.paragraphs[0]
    p_thx.text = "Thank You! Ready for Questions"
    p_thx.font.size = Pt(20)
    p_thx.font.bold = True
    p_thx.font.color.rgb = COLOR_WHITE
    p_thx.alignment = PP_ALIGN.CENTER

    output_path = "Myntra_Bootstrap_2Min_Presentation.pptx"
    prs.save(output_path)
    print("SUCCESS: Saved presentation to " + output_path)

if __name__ == "__main__":
    build_2min_presentation()
