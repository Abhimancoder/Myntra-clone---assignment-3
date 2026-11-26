import sys
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    COLOR_BG = RGBColor(248, 249, 250)         # Soft off-white
    COLOR_PRIMARY = RGBColor(255, 63, 108)      # Myntra Pink (#ff3f6c)
    COLOR_DARK = RGBColor(40, 44, 63)          # Dark Charcoal (#282c3f)
    COLOR_MUTED = RGBColor(105, 110, 121)      # Slate Grey (#696e79)
    COLOR_WHITE = RGBColor(255, 255, 255)
    COLOR_CARD_BG = RGBColor(255, 255, 255)
    COLOR_BORDER = RGBColor(226, 232, 240)      # Light border
    COLOR_DARK_CARD = RGBColor(26, 30, 45)     # Deep navy/charcoal for hero cards
    COLOR_ACCENT_BG = RGBColor(254, 240, 245)  # Light pink accent card

    def add_bg(slide, color=COLOR_BG):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        return shape

    def add_header(slide, title_text, tag_text="MYNTRA CLONE • ASSIGNMENT 3"):
        # Top Accent Line
        top_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.08))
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
        p_tag.font.size = Pt(10)
        p_tag.font.bold = True
        p_tag.font.color.rgb = COLOR_PRIMARY

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.5), Inches(0.7))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(26)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_DARK

        # Footer subtle text
        ft_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.3))
        tf_ft = ft_box.text_frame
        tf_ft.margin_left = tf_ft.margin_top = tf_ft.margin_right = tf_ft.margin_bottom = 0
        p_ft = tf_ft.paragraphs[0]
        p_ft.text = "Myntra Clone • Full-Stack Project Demo | Evaluation Presentation"
        p_ft.font.size = Pt(9)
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
    # SLIDE 1: Title Slide (Hero Dark Theme)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1, COLOR_DARK_CARD)

    # Accent Top Stripe
    top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.12))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = COLOR_PRIMARY
    top_bar.line.fill.background()

    # Brand Pill
    pill = add_card(s1, Inches(0.9), Inches(1.3), Inches(2.5), Inches(0.45), COLOR_PRIMARY, None)
    pill_tf = pill.text_frame
    pill_tf.margin_top = Inches(0.08)
    p_pill = pill_tf.paragraphs[0]
    p_pill.text = "FULL-STACK PROJECT"
    p_pill.font.size = Pt(11)
    p_pill.font.bold = True
    p_pill.font.color.rgb = COLOR_WHITE
    p_pill.alignment = PP_ALIGN.CENTER

    # Main Title
    tbox = s1.shapes.add_textbox(Inches(0.9), Inches(2.0), Inches(11.5), Inches(1.8))
    tf = tbox.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = "Myntra E-Commerce Clone"
    p1.font.size = Pt(44)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_WHITE

    p2 = tf.add_paragraph()
    p2.text = "End-to-End Fashion Storefront • RESTful APIs • Secure Checkout Architecture"
    p2.font.size = Pt(20)
    p2.font.color.rgb = RGBColor(200, 205, 215)
    p2.space_before = Pt(12)

    # Info Cards at bottom of Slide 1
    tech_tags = [
        ("Architecture", "Client-Server (REST API)"),
        ("Frontend", "Modern Vanilla JS / HTML5 / CSS3"),
        ("Backend", "Node.js & Express 5"),
        ("Database", "MongoDB with Mongoose ODM"),
        ("Security", "JWT Tokens + Bcrypt Hashing")
    ]
    card_w = Inches(2.2)
    card_h = Inches(1.5)
    start_x = Inches(0.9)
    gap = Inches(0.18)

    for i, (k, v) in enumerate(tech_tags):
        c_left = start_x + i * (card_w + gap)
        c = add_card(s1, c_left, Inches(4.7), card_w, card_h, RGBColor(38, 43, 62), RGBColor(55, 62, 88))
        ctf = c.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.2)
        ctf.margin_left = Inches(0.18)
        ctf.margin_right = Inches(0.18)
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
    # SLIDE 2: Project Objectives & Problem Solved
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2)
    add_header(s2, "Project Overview & Engineering Objectives")

    cards_s2 = [
        ("1. Real-World E-Commerce Lifecycle", 
         "Simulate the complete end-to-end shopping journey: catalog browsing, instant search, size selection, dynamic bag management, and order placement.",
         "Focus: Seamless user experience matching industry standards."),
        ("2. Robust Full-Stack Separation",
         "Maintain a clean architectural boundary between client-side rendering and server-side business logic using well-documented RESTful endpoints.",
         "Focus: Decoupled frontend & backend micro-structure."),
        ("3. Bulletproof Transaction Security",
         "Prevent common e-commerce vulnerabilities like client-side price tampering by recalculating prices directly on the server at order creation.",
         "Focus: Zero trust on client-submitted prices."),
        ("4. Scalable State & Session Persistence",
         "Manage guest wishlist/cart via browser storage while maintaining authenticated, tamper-proof user sessions via JSON Web Tokens (JWT).",
         "Focus: Fast client responsiveness with secure persistence.")
    ]

    for i, (title, desc, focus) in enumerate(cards_s2):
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
        p.text = title
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK
        
        p_d = ctf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = COLOR_MUTED
        p_d.space_before = Pt(8)
        
        p_f = ctf.add_paragraph()
        p_f.text = "🎯 " + focus
        p_f.font.size = Pt(11)
        p_f.font.bold = True
        p_f.font.color.rgb = COLOR_PRIMARY
        p_f.space_before = Pt(10)

    # =========================================================================
    # SLIDE 3: System Architecture & Tech Stack
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3)
    add_header(s3, "Full-Stack Architecture & Technology Stack")

    tiers = [
        ("FRONTEND TIER", "Vanilla JavaScript (ES6+)\nHTML5 & Responsive CSS\nFetch API & DOM Engine\nLocal Storage State Management\nNetlify Deployment Ready", COLOR_PRIMARY),
        ("BACKEND TIER", "Node.js Runtime\nExpress 5 Framework\nRESTful API Routes\nBcrypt Password Hashing\nRender Deployment Ready", COLOR_DARK),
        ("DATABASE TIER", "MongoDB NoSQL Database\nMongoose ODM Layer\nNormalized Schemas\nIndexed Product Search\nScalable Document Storage", COLOR_PRIMARY),
        ("SECURITY & DEVOPS", "Stateless JWT Auth\nBearer Token Middleware\nCORS Configuration\nDotenv Environment Isolation\nGit Version Controlled", COLOR_DARK)
    ]

    for i, (heading, body, bar_color) in enumerate(tiers):
        cx = Inches(0.8) + i * Inches(2.98)
        card = add_card(s3, cx, Inches(1.7), Inches(2.8), Inches(4.9), COLOR_WHITE, COLOR_BORDER)
        
        # Color bar on top of card
        bar = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, cx, Inches(1.7), Inches(2.8), Inches(0.12))
        bar.fill.solid()
        bar.fill.fore_color.rgb = bar_color
        bar.line.fill.background()
        
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.35)
        ctf.margin_left = ctf.margin_right = Inches(0.25)
        
        p = ctf.paragraphs[0]
        p.text = heading
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK
        
        for line in body.split("\n"):
            p_line = ctf.add_paragraph()
            p_line.text = "• " + line
            p_line.font.size = Pt(12)
            p_line.font.color.rgb = COLOR_MUTED
            p_line.space_before = Pt(10)

    # =========================================================================
    # SLIDE 4: Core Storefront Features
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4)
    add_header(s4, "Storefront Features & Shopping Experience")

    feats = [
        ("Smart Catalog & Filtering", 
         "Instant category filtering across Men, Women, and Kids. Real-time client-side and backend search queries covering product names and brand identifiers."),
        ("Dynamic Discount Engine", 
         "Real-time mathematical calculation of markdown percentages: ((originalPrice - price) / originalPrice) * 100 displayed with bold discount tags."),
        ("Interactive Product Specs", 
         "Dedicated product detail view with multi-size selection (S, M, L, XL), dynamic stock-status awareness, and quick-add validation."),
        ("Persistent Wishlist", 
         "Instant heart toggle animation with localStorage synchronization. Includes a seamless 1-click 'Move to Bag' migration flow.")
    ]

    for i, (title, desc) in enumerate(feats):
        col = i % 2
        row = i // 2
        cx = Inches(0.8) + col * Inches(5.95)
        cy = Inches(1.7) + row * Inches(2.55)
        card = add_card(s4, cx, cy, Inches(5.75), Inches(2.35), COLOR_WHITE, COLOR_BORDER)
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
        p_d.space_before = Pt(12)

    # =========================================================================
    # SLIDE 5: Cart Engineering & Compound Keys (Technical Highlight)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5)
    add_header(s5, "Engineering Deep Dive: Size-Aware Compound Cart Keys")

    # Left Column: The Problem & Solution
    card_l = add_card(s5, Inches(0.8), Inches(1.7), Inches(5.75), Inches(5.0), COLOR_WHITE, COLOR_BORDER)
    tf_l = card_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_right = Inches(0.35)
    tf_l.margin_top = Inches(0.3)

    p = tf_l.paragraphs[0]
    p.text = "The E-Commerce Sizing Challenge"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK

    points_l = [
        ("The Issue in Basic Clones:", "Most simple clones key cart items only by product ID. If a user buys a 'Medium' and a 'Large' shirt, the second overwrites the first."),
        ("Our Solution - Compound Keys:", "Implemented cartKey(productId, size) = 'ID|SIZE'. This treats different sizes of the same SKU as distinct line items."),
        ("Granular Quantity Control:", "Incrementing or decrementing quantity operates on the exact size key without affecting other variants."),
        ("Zero Cart Clutter:", "Automatically cleans up legacy records lacking size descriptors during initialization.")
    ]
    for h, b in points_l:
        p_h = tf_l.add_paragraph()
        p_h.text = "• " + h
        p_h.font.bold = True
        p_h.font.size = Pt(12)
        p_h.font.color.rgb = COLOR_PRIMARY
        p_h.space_before = Pt(8)
        
        p_b = tf_l.add_paragraph()
        p_b.text = b
        p_b.font.size = Pt(11.5)
        p_b.font.color.rgb = COLOR_MUTED
        p_b.space_before = Pt(2)

    # Right Column: Code Logic Showcase
    card_r = add_card(s5, Inches(6.8), Inches(1.7), Inches(5.75), Inches(5.0), COLOR_DARK_CARD, None)
    tf_r = card_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_right = Inches(0.35)
    tf_r.margin_top = Inches(0.3)

    p_rt = tf_r.paragraphs[0]
    p_rt.text = "Frontend Implementation Architecture"
    p_rt.font.size = Pt(16)
    p_rt.font.bold = True
    p_rt.font.color.rgb = COLOR_PRIMARY

    code_snippet = """// Compound Cart Key Generation
function cartKey(id, size) {
  return id + "|" + size;
}

// State Mutation Logic
function addToCart(product, size) {
  const cart = getCart();
  const key = cartKey(product._id, size);
  const existing = cart.find(item => item.key === key);

  if (existing) {
    existing.qty += 1;
  } else {
    cart.push({ key, _id: product._id, size, qty: 1, ... });
  }
  saveCart(cart);
  updateBagCount();
}"""
    p_code = tf_r.add_paragraph()
    p_code.text = code_snippet
    p_code.font.size = Pt(11)
    p_code.font.name = "Consolas"
    p_code.font.color.rgb = RGBColor(220, 230, 245)
    p_code.space_before = Pt(12)

    # =========================================================================
    # SLIDE 6: Security & Authentication Architecture
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_bg(s6)
    add_header(s6, "Security Architecture & Authentication Pipeline")

    sec_cards = [
        ("Credential Protection (Bcrypt)", 
         "Passwords are never stored in plain text.\n\n• Salt rounds: 10\n• One-way adaptive hashing\n• Secure bcrypt.compare on login attempts\n• Length and uniqueness validations"),
        ("Stateless JWT Token Delivery", 
         "Session state is decoupled from the server memory.\n\n• Cryptographically signed with secret key\n• 7-day expiration policy\n• Distributed to client upon valid login\n• Stored in browser localStorage"),
        ("Bearer Auth Middleware", 
         "Reusable 'auth' middleware protects sensitive API routes.\n\n• Extracts Bearer token from HTTP Header\n• Verifies signature validity via jwt.verify\n• Binds verified userId to request context\n• Returns 401 Unauthorized upon invalid token"),
        ("Sanitized User Profiles", 
         "Zero password exposure in application responses.\n\n• Emails normalized to lowercase\n• Case-insensitive duplication prevention\n• UI dynamically reacts to login status\n• One-click session invalidation (Logout)")
    ]

    for i, (title, body) in enumerate(sec_cards):
        col = i % 2
        row = i // 2
        cx = Inches(0.8) + col * Inches(5.95)
        cy = Inches(1.7) + row * Inches(2.55)
        card = add_card(s6, cx, cy, Inches(5.75), Inches(2.35), COLOR_WHITE, COLOR_BORDER)
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = Inches(0.3)
        ctf.margin_top = Inches(0.2)
        
        p = ctf.paragraphs[0]
        p.text = "🔒 " + title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK
        
        for line in body.split("\n"):
            p_line = ctf.add_paragraph()
            p_line.text = line
            p_line.font.size = Pt(11.5)
            p_line.font.color.rgb = COLOR_MUTED
            p_line.space_before = Pt(3)

    # =========================================================================
    # SLIDE 7: Tamper-Proof Order Processing (Judge Favorite)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_bg(s7)
    add_header(s7, "Order Integrity: Zero-Trust Backend Pricing")

    card_s7 = add_card(s7, Inches(0.8), Inches(1.7), Inches(11.733), Inches(5.0), COLOR_WHITE, COLOR_BORDER)
    tf_s7 = card_s7.text_frame
    tf_s7.word_wrap = True
    tf_s7.margin_left = tf_s7.margin_right = Inches(0.4)
    tf_s7.margin_top = Inches(0.3)

    p = tf_s7.paragraphs[0]
    p.text = "Why Client Prices Are Never Trusted"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY

    p_sub = tf_s7.add_paragraph()
    p_sub.text = "In amateur applications, developers often send total amount from frontend to backend, allowing malicious users to alter price in DevTools (e.g., buying a Rs. 3,499 shoe for Rs. 1)."
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = COLOR_DARK
    p_sub.space_before = Pt(6)

    flow_steps = [
        ("1. Client Sends SKU & Size Only", "Frontend submits only product ID, chosen size (S/M/L/XL), and desired quantity. No price field is trusted."),
        ("2. Server-Side Database Verification", "Backend loops over items and fetches the verified Product document directly from MongoDB via Product.findById()."),
        ("3. Strict Size & Stock Validation", "Ensures selected size matches permitted sizes ['S', 'M', 'L', 'XL'] and clamps quantity to valid integers (>= 1)."),
        ("4. Authoritative Bill Computation", "Backend calculates: total += product.price * qty, guaranteeing exact billing before persisting into MongoDB Order collection.")
    ]

    for title, desc in flow_steps:
        p_t = tf_s7.add_paragraph()
        p_t.text = "🛡️ " + title
        p_t.font.bold = True
        p_t.font.size = Pt(13)
        p_t.font.color.rgb = COLOR_DARK
        p_t.space_before = Pt(10)
        
        p_d = tf_s7.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(11.5)
        p_d.font.color.rgb = COLOR_MUTED
        p_d.space_before = Pt(2)

    # =========================================================================
    # SLIDE 8: Database Schema Design (Mongoose / MongoDB)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_bg(s8)
    add_header(s8, "Database Schema & Entity Relationship Model")

    schemas = [
        ("USER MODEL", "User authentication & credentials", [
            ("name", "String (Required)"),
            ("email", "String (Unique, Lowercase)"),
            ("password", "String (Bcrypt Hashed)"),
            ("createdAt", "Date (Timestamp)")
        ]),
        ("PRODUCT MODEL", "Catalog inventory & metadata", [
            ("brand", "String (e.g. Nike, Zara)"),
            ("name", "String (Product title)"),
            ("price", "Number (Selling price)"),
            ("originalPrice", "Number (MRP for discount)"),
            ("category", "String (Men, Women, Kids)"),
            ("image", "String (Asset URL)")
        ]),
        ("ORDER MODEL", "Purchased snapshot & fulfillment", [
            ("user", "ObjectId (Ref: User)"),
            ("items[]", "Array of line items"),
            ("items.size", "String (S, M, L, XL)"),
            ("items.qty", "Number (Quantity)"),
            ("total", "Number (Verified bill)"),
            ("createdAt", "Date (Order timestamp)")
        ])
    ]

    for i, (title, subtitle, fields) in enumerate(schemas):
        cx = Inches(0.8) + i * Inches(3.98)
        card = add_card(s8, cx, Inches(1.7), Inches(3.75), Inches(4.9), COLOR_WHITE, COLOR_BORDER)
        
        bar = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, cx, Inches(1.7), Inches(3.75), Inches(0.12))
        bar.fill.solid()
        bar.fill.fore_color.rgb = COLOR_PRIMARY if i == 2 else COLOR_DARK
        bar.line.fill.background()
        
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.3)
        ctf.margin_left = ctf.margin_right = Inches(0.25)
        
        p = ctf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_DARK
        
        p_sub = ctf.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.size = Pt(10.5)
        p_sub.font.color.rgb = COLOR_MUTED
        p_sub.space_before = Pt(3)
        
        for fname, ftype in fields:
            p_f = ctf.add_paragraph()
            p_f.text = f"• {fname}: "
            p_f.font.size = Pt(11.5)
            p_f.font.bold = True
            p_f.font.color.rgb = COLOR_PRIMARY
            p_f.space_before = Pt(8)
            
            # append type text
            run = p_f.add_run()
            run.text = ftype
            run.font.bold = False
            run.font.color.rgb = COLOR_DARK

    # =========================================================================
    # SLIDE 9: Live Demo Workflow (What Judges See)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_bg(s9)
    add_header(s9, "Live Demonstration Walkthrough Steps")

    demo_steps = [
        ("Step 1", "Storefront & Filter", "Browse product grid, filter by category (Men/Women/Kids), and execute live keyword search."),
        ("Step 2", "Product Detail & Size", "View high-res previews, observe discount percentage calculations, and select SKU size."),
        ("Step 3", "Wishlist Migration", "Toggle heart icon to save items in Wishlist, then execute one-click 'Move to Bag' transition."),
        ("Step 4", "Bag & Compound Keys", "Adjust quantities, verify compound keys for multi-size handling, and review subtotal."),
        ("Step 5", "Auth & Safe Order", "Sign in with JWT authentication, place order, and verify transaction in order history.")
    ]

    for i, (step_num, step_title, step_desc) in enumerate(demo_steps):
        cx = Inches(0.8) + i * Inches(2.38)
        card = add_card(s9, cx, Inches(1.8), Inches(2.22), Inches(4.7), COLOR_WHITE, COLOR_BORDER)
        
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.25)
        ctf.margin_left = ctf.margin_right = Inches(0.18)
        
        p_step = ctf.paragraphs[0]
        p_step.text = step_num.upper()
        p_step.font.size = Pt(11)
        p_step.font.bold = True
        p_step.font.color.rgb = COLOR_PRIMARY
        
        p_title = ctf.add_paragraph()
        p_title.text = step_title
        p_title.font.size = Pt(14)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_DARK
        p_title.space_before = Pt(6)
        
        p_desc = ctf.add_paragraph()
        p_desc.text = step_desc
        p_desc.font.size = Pt(11)
        p_desc.font.color.rgb = COLOR_MUTED
        p_desc.space_before = Pt(12)

    # =========================================================================
    # SLIDE 10: Future Roadmap & Conclusion
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_bg(s10, COLOR_DARK_CARD)

    top_bar10 = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.12))
    top_bar10.fill.solid()
    top_bar10.fill.fore_color.rgb = COLOR_PRIMARY
    top_bar10.line.fill.background()

    # Title
    tbox10 = s10.shapes.add_textbox(Inches(0.9), Inches(0.8), Inches(11.5), Inches(1.2))
    tf10 = tbox10.text_frame
    tf10.word_wrap = True
    p10 = tf10.paragraphs[0]
    p10.text = "Future Roadmap & Project Conclusion"
    p10.font.size = Pt(32)
    p10.font.bold = True
    p10.font.color.rgb = COLOR_WHITE

    # 3 Roadmap Cards
    road_items = [
        ("Payment Gateway", "Integrate Razorpay or Stripe for real-time card, UPI, and net-banking transactions with webhook verification."),
        ("Admin Inventory Dashboard", "Role-based access control (RBAC) allowing admins to manage products, adjust prices, and monitor order fulfillment."),
        ("Reviews & Ratings Engine", "User reviews, star ratings, and community image uploads to boost customer trust and social proof.")
    ]

    for i, (title, desc) in enumerate(road_items):
        cx = Inches(0.9) + i * Inches(3.98)
        card = add_card(s10, cx, Inches(2.2), Inches(3.75), Inches(2.5), RGBColor(38, 43, 62), RGBColor(55, 62, 88))
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.25)
        ctf.margin_left = ctf.margin_right = Inches(0.25)
        
        p = ctf.paragraphs[0]
        p.text = "🚀 " + title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY
        
        p_d = ctf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(11.5)
        p_d.font.color.rgb = RGBColor(200, 205, 215)
        p_d.space_before = Pt(8)

    # Bottom Thank you message
    thx_card = add_card(s10, Inches(0.9), Inches(5.1), Inches(11.533), Inches(1.6), RGBColor(48, 54, 76), None)
    thx_tf = thx_card.text_frame
    thx_tf.word_wrap = True
    thx_tf.margin_top = Inches(0.3)
    thx_tf.margin_left = thx_tf.margin_right = Inches(0.4)
    
    p_thx = thx_tf.paragraphs[0]
    p_thx.text = "Thank You! Questions & Discussion"
    p_thx.font.size = Pt(22)
    p_thx.font.bold = True
    p_thx.font.color.rgb = COLOR_WHITE
    p_thx.alignment = PP_ALIGN.CENTER
    
    p_sub_thx = thx_tf.add_paragraph()
    p_sub_thx.text = "Full-Stack Myntra Clone • Developed with Node.js, Express, MongoDB & Modern Vanilla JavaScript"
    p_sub_thx.font.size = Pt(13)
    p_sub_thx.font.color.rgb = COLOR_PRIMARY
    p_sub_thx.space_before = Pt(6)
    p_sub_thx.alignment = PP_ALIGN.CENTER

    output_path = "Myntra_Clone_Presentation.pptx"
    prs.save(output_path)
    print("SUCCESS: Saved presentation to " + output_path)

if __name__ == "__main__":
    build_presentation()
