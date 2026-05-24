from flask import Flask, render_template, request, session, jsonify, make_response
import json
import os
from model import predict_risk, train_model
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
import io

app = Flask(__name__)
app.secret_key = 'caregen_secret_key_2025'

# Load static data
with open('static/translations.json', encoding='utf-8') as f:
    translations = json.load(f)

with open('static/ngos.json', encoding='utf-8') as f:
    ngo_data = json.load(f)

# Train model on startup
if not os.path.exists('model.pkl'):
    train_model()


def get_lang():
    return session.get('lang', 'en')


def get_ngos(location):
    location = location.lower().strip()
    for key in ngo_data:
        if key in location or location in key:
            return ngo_data[key]
    return ngo_data['default']


@app.route('/')
def index():
    lang = get_lang()
    t = translations[lang]
    return render_template('index.html', t=t, lang=lang)


@app.route('/set_language/<lang>')
def set_language(lang):
    if lang in ['en', 'te', 'hi']:
        session['lang'] = lang
    return jsonify({'status': 'ok'})


@app.route('/awareness')
def awareness():
    lang = get_lang()
    t = translations[lang]
    return render_template('awareness.html', t=t, lang=lang)


@app.route('/assessment', methods=['GET', 'POST'])
def assessment():
    lang = get_lang()
    t = translations[lang]
    if request.method == 'POST':
        name = request.form.get('name', '')
        age = int(request.form.get('age', 25))
        location = request.form.get('location', '')
        hb = float(request.form.get('hb', 12.0))
        mcv = float(request.form.get('mcv', 80.0))
        mch = float(request.form.get('mch', 27.0))
        family_history = int(request.form.get('family_history', 0))
        carrier_status = int(request.form.get('carrier_status', 0))
        pregnancy = int(request.form.get('pregnancy', 0))

        result = predict_risk(age, family_history, carrier_status, pregnancy, hb, mcv, mch)
        ngos = get_ngos(location)

        session['last_result'] = {
            'name': name, 'age': int(age), 'location': location,
            'hb': float(hb), 'mcv': float(mcv), 'mch': float(mch),
            'family_history': int(family_history),
            'carrier_status': int(carrier_status),
            'pregnancy': int(pregnancy),
            'risk_level': str(result['risk_level']),
            'risk_color': str(result['risk_color']),
            'risk_score': int(result['risk_score']),
            'confidence': float(result['confidence']),
        }

        return render_template('result.html', t=t, lang=lang,
                               result=result, ngos=ngos,
                               name=name, location=location,
                               hb=hb, mcv=mcv, mch=mch,
                               age=age)

    return render_template('assessment.html', t=t, lang=lang)


@app.route('/download_report')
def download_report():
    data = session.get('last_result', {})
    if not data:
        return "No result found", 404

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter,
                            rightMargin=inch, leftMargin=inch,
                            topMargin=inch, bottomMargin=inch)

    styles = getSampleStyleSheet()
    story = []

    # Title
    title_style = ParagraphStyle('Title', parent=styles['Title'],
                                 fontSize=22, textColor=colors.HexColor('#1a3c6e'),
                                 spaceAfter=12)
    story.append(Paragraph("CareGen AI — Thalassemia Risk Report", title_style))
    story.append(Spacer(1, 0.2 * inch))

    # Patient Info
    story.append(Paragraph("Patient Information", styles['Heading2']))
    patient_data = [
        ['Name', data.get('name', 'N/A')],
        ['Age', str(data.get('age', 'N/A'))],
        ['Location', data.get('location', 'N/A')],
    ]
    pt = Table(patient_data, colWidths=[2 * inch, 4 * inch])
    pt.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#eff6ff')),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(pt)
    story.append(Spacer(1, 0.2 * inch))

    # Test Values
    story.append(Paragraph("Blood Test Values", styles['Heading2']))
    test_data = [
        ['Parameter', 'Value', 'Normal Range'],
        ['Hemoglobin (HB)', f"{data.get('hb', 'N/A')} g/dL", '12.0 - 17.5 g/dL'],
        ['MCV', f"{data.get('mcv', 'N/A')} fL", '80 - 100 fL'],
        ['MCH', f"{data.get('mch', 'N/A')} pg", '27 - 33 pg'],
    ]
    tt = Table(test_data, colWidths=[2 * inch, 2 * inch, 2 * inch])
    tt.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a3c6e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f8f8')]),
    ]))
    story.append(tt)
    story.append(Spacer(1, 0.2 * inch))

    # Risk Result
    risk_level = data.get('risk_level', 'N/A')
    risk_colors_map = {'Low': '#16a34a', 'Medium': '#ea580c', 'High': '#dc2626'}
    risk_color = risk_colors_map.get(risk_level, '#333')

    story.append(Paragraph("Risk Assessment Result", styles['Heading2']))
    risk_style = ParagraphStyle('Risk', parent=styles['Normal'],
                                fontSize=16, textColor=colors.HexColor(risk_color),
                                fontName='Helvetica-Bold', spaceAfter=8)
    story.append(Paragraph(f"Risk Level: {risk_level} Risk", risk_style))
    story.append(Paragraph(f"Confidence: {data.get('confidence', 'N/A')}%", styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))

    # Recommendation
    story.append(Paragraph("Recommendation", styles['Heading2']))
    if risk_level == 'High':
        rec = "Your results indicate HIGH risk. Please consult a hematologist immediately and contact a Thalassemia foundation near you."
    elif risk_level == 'Medium':
        rec = "Your results indicate MEDIUM risk. Please consult a doctor for further testing and genetic counseling."
    else:
        rec = "Your results indicate LOW risk. Continue regular health checkups and maintain awareness."
    story.append(Paragraph(rec, styles['Normal']))
    story.append(Spacer(1, 0.3 * inch))

    story.append(Paragraph("— Generated by CareGen AI | For medical purposes only —",
                            ParagraphStyle('Footer', parent=styles['Normal'],
                                           fontSize=9, textColor=colors.grey,
                                           alignment=1)))

    doc.build(story)
    buffer.seek(0)

    response = make_response(buffer.read())
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'attachment; filename=CareGen_Report_{data.get("name", "Patient")}.pdf'
    return response


if __name__ == '__main__':
    app.run(debug=True, port=5001)
