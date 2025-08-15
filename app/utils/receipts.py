from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import datetime
import json
import io
from typing import Dict, Any
from app.models import Transaction

def generate_pdf_receipt(transaction: Transaction) -> bytes:
    """Générer un reçu PDF pour une transaction"""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    
    # Style personnalisé pour le titre
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=1,  # Centré
        textColor=colors.darkblue
    )
    
    # Contenu du document
    story = []
    
    # En-tête
    story.append(Paragraph("RCW-E25 TRANSACTION MANAGEMENT", title_style))
    story.append(Paragraph("REÇU DE TRANSACTION", styles['Heading2']))
    story.append(Spacer(1, 20))
    
    # Informations de la transaction
    transaction_data = [
        ['Numéro de Transaction:', transaction.numero_transaction],
        ['Date de Création:', transaction.created_at.strftime('%d/%m/%Y %H:%M:%S')],
        ['Statut:', transaction.statut.value.upper()],
        ['Service:', transaction.service.nom.value.upper()],
        ['', ''],
        ['EXPÉDITEUR', ''],
        ['Nom:', f"{transaction.client.prenom} {transaction.client.nom}"],
        ['Email:', transaction.client.email],
        ['Téléphone:', transaction.client.telephone or 'N/A'],
        ['', ''],
        ['BÉNÉFICIAIRE', ''],
        ['Nom:', f"{transaction.prenom_beneficiaire} {transaction.nom_beneficiaire}"],
        ['Téléphone:', transaction.telephone_beneficiaire or 'N/A'],
        ['Pays de Destination:', transaction.pays_destination],
        ['', ''],
        ['DÉTAILS FINANCIERS', ''],
        ['Montant Envoyé:', f"{transaction.montant_envoye:.2f} {transaction.devise_source}"],
        ['Taux de Change:', f"{transaction.taux_change.taux:.4f}" if transaction.taux_change else 'N/A'],
        ['Commission:', f"{transaction.commission:.2f} {transaction.devise_source}"],
        ['Montant Reçu:', f"{transaction.montant_recu:.2f} {transaction.devise_destination}"],
        ['', ''],
        ['Agent:', f"{transaction.agent.prenom} {transaction.agent.nom}"],
        ['Référence Externe:', transaction.reference_externe or 'En attente'],
    ]
    
    if transaction.notes:
        transaction_data.append(['Notes:', transaction.notes])
    
    # Créer le tableau
    table = Table(transaction_data, colWidths=[2*inch, 4*inch])
    table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 5), (-1, 5), colors.lightgrey),  # EXPÉDITEUR
        ('BACKGROUND', (0, 10), (-1, 10), colors.lightgrey),  # BÉNÉFICIAIRE
        ('BACKGROUND', (0, 15), (-1, 15), colors.lightgrey),  # DÉTAILS FINANCIERS
    ]))
    
    story.append(table)
    story.append(Spacer(1, 30))
    
    # Pied de page
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        alignment=1,
        textColor=colors.grey
    )
    
    story.append(Paragraph(
        f"Document généré le {datetime.now().strftime('%d/%m/%Y à %H:%M:%S')}<br/>"
        "RCW-E25 Digital Transaction Management API<br/>"
        "Institut Teccart - Raoul Elouga",
        footer_style
    ))
    
    # Construire le PDF
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()

def generate_json_receipt(transaction: Transaction) -> Dict[str, Any]:
    """Générer un reçu JSON pour une transaction"""
    return {
        "receipt_info": {
            "generated_at": datetime.now().isoformat(),
            "format": "JSON",
            "api_version": "1.0"
        },
        "transaction": {
            "numero_transaction": transaction.numero_transaction,
            "created_at": transaction.created_at.isoformat(),
            "updated_at": transaction.updated_at.isoformat() if transaction.updated_at else None,
            "statut": transaction.statut.value,
            "service": transaction.service.nom.value,
            "reference_externe": transaction.reference_externe
        },
        "expediteur": {
            "nom": transaction.client.nom,
            "prenom": transaction.client.prenom,
            "email": transaction.client.email,
            "telephone": transaction.client.telephone
        },
        "beneficiaire": {
            "nom": transaction.nom_beneficiaire,
            "prenom": transaction.prenom_beneficiaire,
            "telephone": transaction.telephone_beneficiaire,
            "pays_destination": transaction.pays_destination
        },
        "details_financiers": {
            "montant_envoye": {
                "valeur": transaction.montant_envoye,
                "devise": transaction.devise_source
            },
            "montant_recu": {
                "valeur": transaction.montant_recu,
                "devise": transaction.devise_destination
            },
            "commission": {
                "valeur": transaction.commission,
                "devise": transaction.devise_source
            },
            "taux_change": {
                "valeur": transaction.taux_change.taux if transaction.taux_change else None,
                "date_effective": transaction.taux_change.date_effective.isoformat() if transaction.taux_change else None
            }
        },
        "agent": {
            "nom": transaction.agent.nom,
            "prenom": transaction.agent.prenom,
            "email": transaction.agent.email
        },
        "notes": transaction.notes,
        "timestamps": {
            "date_validation": transaction.date_validation.isoformat() if transaction.date_validation else None,
            "date_annulation": transaction.date_annulation.isoformat() if transaction.date_annulation else None
        }
    }
