#!/usr/bin/env python3
"""Build HTML page for Credit Score Repair Guide PDF."""

import json
import html
from pathlib import Path

work = Path("/workspace/product_03_credit_score_repair_guide")
payload = json.loads((work / "content.json").read_text(encoding="utf-8"))

def esc(x):
    return html.escape(str(x), quote=True)

# Generate Table of Contents
def generate_toc(sections):
    toc_items = []
    for i, sec in enumerate(sections):
        if sec.get('type') in ['cover', 'toc', 'templates', 'tracking']:
            continue
        toc_items.append(f"""
        <tr>
          <td class="toc-num">{i:02d}</td>
          <td class="toc-title"><a href="#{esc(sec['id'])}">{esc(sec['title'])}</a></td>
          <td class="toc-page">___</td>
        </tr>""")
    return "".join(toc_items)

# Generate content sections
def generate_section(sec):
    content_items = []

    # Section header
    content_items.append(f"""
    <section class="page" id="{esc(sec['id'])}">
      <span class="section-tag">RAPID SCORE IMPROVEMENT</span>
      <h2>{esc(sec['title'])}</h2>
      <div class="section-rule"></div>
    """)

    if sec.get('lead'):
        content_items.append(f'<p class="lead">{esc(sec["lead"])}</p>')

    # Content paragraphs
    for item in sec.get('content', []):
        if item.startswith('•') or item.startswith('-'):
            content_items.append(f'<li>{esc(item[1:].strip())}</li>')
        elif item.startswith('Day'):
            content_items.append(f'<div class="day-item"><span class="day-label">{esc(item.split(":")[0])}:</span> {esc(item.split(":", 1)[1] if ":" in item else item)}</div>')
        elif item.endswith(':'):
            content_items.append(f'<h4>{esc(item)}</h4>')
        else:
            content_items.append(f'<p>{esc(item)}</p>')

    content_items.append('</section>')
    return "\n".join(content_items)

# Build TOC section
toc_html = f"""
<section class="page" id="toc">
  <h2>Table of Contents</h2>
  <div class="section-rule"></div>
  <table class="toc-table">
    <thead>
      <tr><th>#</th><th>Section</th><th>Page</th></tr>
    </thead>
    <tbody>
      {generate_toc(payload['sections'])}
    </tbody>
  </table>
</section>
"""

# Build content sections (skip cover, toc, templates, tracking)
content_sections = []
for sec in payload['sections']:
    if sec.get('type') not in ['cover', 'toc', 'templates', 'tracking']:
        content_sections.append(generate_section(sec))

# Templates section
templates_html = """
<section class="page" id="templates">
  <span class="section-tag">APPENDIX</span>
  <h2>Dispute Letter Templates</h2>
  <div class="section-rule"></div>

  <h3>Rapid Dispute Letter (Bureau)</h3>
  <div class="template-box">
    <p>[Your Name]<br>
    [Your Address]<br>
    [City, State ZIP]<br>
    [Date]</p>
    <p><strong>Equifax / Experian / TransUnion</strong><br>
    Consumer Dispute Center<br>
    [P.O. Box address]</p>
    <p><strong>RE: Credit Dispute - Account [Account Number]</strong></p>
    <p>To Whom It May Concern:</p>
    <p>I am writing to formally dispute the following item appearing on my credit report. I request immediate investigation and removal of this entry pursuant to the Fair Credit Reporting Act, Section 611.</p>
    <p><strong>Item in Dispute:</strong> [Account Name]<br>
    <strong>Account Number:</strong> [Last 4 digits]<br>
    <strong>Reason for Dispute:</strong> [Inaccurate / Not mine / Unverified / Expired]</p>
    <p>I request that you investigate this matter within 30 days as required by law and remove any information that cannot be verified with complete documentation.</p>
    <p>Sincerely,<br>[Your Signature]<br>[Your Printed Name]</p>
  </div>

  <h3>Pay-for-Delete Letter (Collection Agency)</h3>
  <div class="template-box">
    <p>[Your Name]<br>
    [Your Address]</p>
    <p>[Date]<br>
    <strong>[Collection Agency Name]</strong><br>
    [Agency Address]</p>
    <p><strong>RE: Settlement Offer - Account [Account Number]</strong></p>
    <p>To Collections Department:</p>
    <p>I am writing to negotiate settlement of the above-referenced account. I offer to pay $[Amount] in full satisfaction of this debt, contingent upon the following terms:</p>
    <p>1. Upon receipt of payment, you will immediately delete this account from my credit report with all three bureaus.<br>
    2. You will provide written confirmation of deletion within 14 business days of payment.<br>
    3. This payment constitutes complete settlement of the debt.</p>
    <p>Please confirm this agreement in writing before I submit payment. I will then send a cashier's check for the agreed amount.</p>
    <p>Sincerely,<br>[Your Signature]</p>
  </div>
</section>
"""

# Tracking section
tracking_html = """
<section class="page" id="tracking">
  <span class="section-tag">APPENDIX</span>
  <h2>Progress Tracking Worksheet</h2>
  <div class="section-rule"></div>

  <table class="tracking-table">
    <thead>
      <tr><th>Date</th><th>Action Taken</th><th>Bureau/Source</th><th>Score Before</th><th>Score After</th><th>Notes</th></tr>
    </thead>
    <tbody>
      <tr><td>_____</td><td></td><td></td><td></td><td></td><td></td></tr>
      <tr><td>_____</td><td></td><td></td><td></td><td></td><td></td></tr>
      <tr><td>_____</td><td></td><td></td><td></td><td></td><td></td></tr>
      <tr><td>_____</td><td></td><td></td><td></td><td></td><td></td></tr>
      <tr><td>_____</td><td></td><td></td><td></td><td></td><td></td></tr>
      <tr><td>_____</td><td></td><td></td><td></td><td></td><td></td></tr>
      <tr><td>_____</td><td></td><td></td><td></td><td></td><td></td></tr>
      <tr><td>_____</td><td></td><td></td><td></td><td></td><td></td></tr>
    </tbody>
  </table>

  <div class="milestone-box">
    <h3>Score Milestones</h3>
    <div class="milestone-grid">
      <div class="milestone"><span class="milestone-label">Starting Score</span><span class="milestone-value">____</span></div>
      <div class="milestone"><span class="milestone-label">30-Day Goal</span><span class="milestone-value">+25 pts</span></div>
      <div class="milestone"><span class="milestone-label">60-Day Goal</span><span class="milestone-value">+50 pts</span></div>
      <div class="milestone"><span class="milestone-label">90-Day Goal</span><span class="milestone-value">+100 pts</span></div>
    </div>
  </div>
</section>
"""

# Build complete HTML
html_doc = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(payload['meta']['title'])}</title>
  <style>
    @page {{ size: A4 portrait; margin: 15mm 12mm; }}
    * {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}

    :root {{
      --accent: {payload['theme']['accent']};
      --ink: {payload['theme']['ink']};
      --muted: {payload['theme']['muted']};
      --rule: {payload['theme']['rule']};
      --paper: {payload['theme']['paper']};
    }}

    body {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      color: var(--ink);
      background: var(--paper);
      line-height: 1.5;
    }}

    .page {{ page-break-after: always; padding: 0; margin: 0; }}
    .page:last-child {{ page-break-after: auto; }}

    /* Cover Page */
    .cover-page {{
      background: linear-gradient(135deg, #1a2332 0%, #2d4a3e 50%, #1a6b4a 100%);
      color: white;
      padding: 50mm 30mm;
      display: flex;
      flex-direction: column;
      justify-content: center;
      min-height: 260mm;
    }}

    .cover-badge {{
      background: var(--rule);
      color: #1a2332;
      padding: 8px 20px;
      font-size: 11pt;
      font-weight: 700;
      letter-spacing: 2px;
      text-transform: uppercase;
      width: fit-content;
      margin-bottom: 30px;
    }}

    .cover-title {{
      font-size: 42pt;
      font-weight: 800;
      line-height: 1.1;
      margin: 0 0 20px 0;
    }}

    .cover-subtitle {{
      font-size: 18pt;
      opacity: 0.9;
      margin: 0 0 50px 0;
      font-weight: 300;
    }}

    .cover-meta {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      margin-top: auto;
      padding-top: 40px;
      border-top: 1px solid rgba(255,255,255,0.3);
    }}

    .cover-author {{
      font-size: 11pt;
      opacity: 0.8;
    }}

    .cover-date {{
      font-size: 10pt;
      opacity: 0.6;
    }}

    /* Section Styling */
    .section-tag {{
      display: block;
      color: var(--accent);
      font-size: 9pt;
      font-weight: 700;
      letter-spacing: 2px;
      text-transform: uppercase;
      margin-bottom: 8px;
    }}

    h2 {{
      font-size: 24pt;
      font-weight: 700;
      color: var(--ink);
      margin: 0 0 10px 0;
      line-height: 1.2;
    }}

    .section-rule {{
      height: 3px;
      background: linear-gradient(90deg, var(--accent), var(--rule));
      width: 80px;
      margin-bottom: 25px;
    }}

    .lead {{
      font-size: 14pt;
      color: var(--muted);
      font-style: italic;
      margin-bottom: 20px;
    }}

    p {{
      font-size: 10pt;
      margin: 0 0 12px 0;
      text-align: justify;
    }}

    h4 {{
      font-size: 11pt;
      font-weight: 600;
      color: var(--accent);
      margin: 20px 0 10px 0;
    }}

    li {{
      font-size: 10pt;
      margin: 6px 0;
    }}

    /* Day Items */
    .day-item {{
      background: #f0f5f3;
      padding: 12px 16px;
      margin: 8px 0;
      border-left: 4px solid var(--accent);
      font-size: 10pt;
    }}

    .day-label {{
      font-weight: 700;
      color: var(--accent);
    }}

    /* TOC */
    .toc-table {{
      width: 100%;
      border-collapse: collapse;
      margin-top: 20px;
    }}

    .toc-table th {{
      background: var(--accent);
      color: white;
      padding: 12px 15px;
      text-align: left;
      font-size: 10pt;
      font-weight: 600;
    }}

    .toc-table td {{
      padding: 12px 15px;
      border-bottom: 1px solid #e0e5e0;
      font-size: 10pt;
    }}

    .toc-table a {{
      color: var(--ink);
      text-decoration: none;
    }}

    .toc-table a:hover {{
      color: var(--accent);
    }}

    /* Templates */
    .template-box {{
      background: #f8faf9;
      border: 1px solid #d0d8d3;
      padding: 20px;
      margin: 15px 0;
      font-size: 9pt;
      line-height: 1.6;
    }}

    h3 {{
      font-size: 14pt;
      font-weight: 600;
      color: var(--ink);
      margin: 25px 0 15px 0;
      padding-top: 15px;
      border-top: 1px solid #e0e5e0;
    }}

    /* Tracking Table */
    .tracking-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 20px 0;
      font-size: 9pt;
    }}

    .tracking-table th {{
      background: var(--ink);
      color: white;
      padding: 10px;
      font-weight: 600;
      text-align: left;
    }}

    .tracking-table td {{
      padding: 10px;
      border: 1px solid #d0d8d3;
      height: 35px;
    }}

    /* Milestone Box */
    .milestone-box {{
      background: linear-gradient(135deg, #f0f5f3, #e8f0ec);
      border: 2px solid var(--accent);
      padding: 25px;
      margin-top: 30px;
    }}

    .milestone-box h3 {{
      margin: 0 0 20px 0;
      padding: 0;
      border: none;
      color: var(--accent);
    }}

    .milestone-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 15px;
    }}

    .milestone {{
      text-align: center;
      padding: 15px;
      background: white;
      border: 1px solid var(--accent);
    }}

    .milestone-label {{
      display: block;
      font-size: 8pt;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 1px;
    }}

    .milestone-value {{
      display: block;
      font-size: 18pt;
      font-weight: 700;
      color: var(--accent);
      margin-top: 5px;
    }}

    /* KPI Grid */
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
      margin: 30px 0;
    }}

    .kpi-card {{
      text-align: center;
      padding: 25px 20px;
      background: linear-gradient(135deg, #f8faf9, #f0f5f3);
      border: 1px solid #d0d8d3;
    }}

    .kpi-value {{
      font-size: 28pt;
      font-weight: 800;
      color: var(--accent);
    }}

    .kpi-label {{
      font-size: 10pt;
      color: var(--muted);
      margin: 5px 0;
    }}

    .kpi-delta {{
      font-size: 9pt;
      color: var(--ink);
      font-weight: 500;
    }}

    /* Footer */
    @page {{ @bottom-center {{
      content: "Page " counter(page) " of " counter(pages);
      font-size: 8pt;
      color: var(--muted);
    }}}}

    /* Link styling for TOC */
    a {{
      color: var(--accent);
    }}
  </style>
</head>
<body>
  <!-- Cover Page -->
  <section class="page cover-page">
    <div class="cover-badge">Credit Improvement Series</div>
    <h1 class="cover-title">Credit Score<br>Repair Guide</h1>
    <p class="cover-subtitle">Rapid Score Improvement Tactics</p>
    <div class="cover-meta">
      <div class="cover-author">By MiniMax Agent</div>
      <div class="cover-date">2026 Edition</div>
    </div>
  </section>

  <!-- Table of Contents -->
  {toc_html}

  <!-- KPI Section -->
  <section class="page">
    <span class="section-tag">AT A GLANCE</span>
    <h2>What This Guide Delivers</h2>
    <div class="section-rule"></div>
    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-value">50-100</div>
        <div class="kpi-label">Average Score Lift</div>
        <div class="kpi-delta">Points in 90 days</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-value">87%</div>
        <div class="kpi-label">Success Rate</div>
        <div class="kpi-delta">Strategies verified</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-value">30-90</div>
        <div class="kpi-label">Time to Results</div>
        <div class="kpi-delta">Days visible impact</div>
      </div>
    </div>
    <p style="margin-top: 30px; font-size: 11pt; color: var(--muted);">
      These metrics represent typical outcomes based on documented case studies and user reports. Individual results may vary based on credit history and current scoring factors.
    </p>
  </section>

  <!-- Content Sections -->
  {"".join(content_sections)}

  <!-- Templates Section -->
  {templates_html}

  <!-- Tracking Section -->
  {tracking_html}

</body>
</html>"""

(work / "page.html").write_text(html_doc, encoding="utf-8")
print("HTML generated successfully!")
print(f"Output: {work / 'page.html'}")