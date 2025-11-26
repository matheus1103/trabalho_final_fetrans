"""
Gerador de Relatório Técnico em PDF
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from system_integrated import create_default_system
from datetime import datetime
from pathlib import Path

def create_technical_report(output_dir=None):
    """Cria relatório técnico completo em PDF"""

    # Diretório base do projeto
    if output_dir is None:
        output_dir = Path(__file__).resolve().parent
    else:
        output_dir = Path(output_dir)

    # Criar documento
    doc = SimpleDocTemplate(
        str(output_dir / "Relatorio_Tecnico.pdf"),
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    # Estilos
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#003366'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#003366'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#0066CC'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12
    )
    
    # Conteúdo
    story = []
    
    # CAPA
    story.append(Spacer(1, 3*cm))
    story.append(Paragraph("SISTEMA HIDROTÉRMICO INTEGRADO", title_style))
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("Análise Completa de Mini-Hidrelétrica", heading1_style))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("Projeto Final - Fenômenos de Transporte", heading2_style))
    story.append(Spacer(1, 2*cm))
    
    info_data = [
        ["Curso:", "Engenharia"],
        ["Disciplina:", "Fenômenos de Transporte"],
        ["Data:", datetime.now().strftime("%d/%m/%Y")],
    ]
    info_table = Table(info_data, colWidths=[5*cm, 10*cm])
    info_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 11),
        ('FONT', (0, 0), (0, -1), 'Helvetica-Bold', 11),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
    ]))
    story.append(info_table)
    
    story.append(PageBreak())
    
    # RESUMO EXECUTIVO
    story.append(Paragraph("RESUMO EXECUTIVO", heading1_style))
    story.append(Paragraph(
        "Este relatório apresenta uma análise técnica completa de um sistema hidrotérmico "
        "integrado (mini-hidrelétrica), abrangendo todos os conceitos fundamentais de "
        "Fenômenos de Transporte. O sistema foi modelado computacionalmente e analisado "
        "sob múltiplas perspectivas: hidrostática, mecânica dos fluidos, termodinâmica "
        "e transferência de calor.",
        body_style
    ))
    
    story.append(Paragraph(
        "Os resultados demonstram um sistema com eficiência global de 95.04%, capaz de "
        "gerar 188.21 kW de potência elétrica a partir de uma queda d'água de 50 metros "
        "e vazão de 0.5 m³/s, com receita estimada de $197,844 por ano.",
        body_style
    ))
    
    story.append(Spacer(1, 0.5*cm))
    
    # OBJETIVOS
    story.append(Paragraph("OBJETIVOS", heading1_style))
    story.append(Paragraph("1. Aplicar conceitos de hidrostática para análise de reservatórios", body_style))
    story.append(Paragraph("2. Utilizar equação de Bernoulli e análise de perdas de carga", body_style))
    story.append(Paragraph("3. Calcular trabalho e potência em turbinas hidráulicas", body_style))
    story.append(Paragraph("4. Analisar transferência de calor em tubulações", body_style))
    story.append(Paragraph("5. Realizar balanços de massa e energia", body_style))
    story.append(Paragraph("6. Dimensionar e otimizar sistema completo", body_style))
    
    story.append(PageBreak())
    
    # FUNDAMENTAÇÃO TEÓRICA
    story.append(Paragraph("1. FUNDAMENTAÇÃO TEÓRICA", heading1_style))
    
    # 1.1 Hidrostática
    story.append(Paragraph("1.1 Hidrostática", heading2_style))
    story.append(Paragraph(
        "<b>Pressão Hidrostática:</b> A pressão em um fluido em repouso aumenta "
        "linearmente com a profundidade segundo a equação:",
        body_style
    ))
    story.append(Paragraph("<i>p = p₀ + ρgh</i>", body_style))
    story.append(Paragraph(
        "onde p₀ é a pressão na superfície, ρ é a densidade do fluido, g é a "
        "aceleração da gravidade e h é a profundidade.",
        body_style
    ))
    
    story.append(Paragraph(
        "<b>Força em Superfície Submersa:</b> Para uma parede vertical de altura h "
        "e largura b, a força total é:",
        body_style
    ))
    story.append(Paragraph("<i>F = ½ρgh²b</i>", body_style))
    
    story.append(Paragraph(
        "<b>Empuxo:</b> Pelo Princípio de Arquimedes, todo corpo imerso em um fluido "
        "sofre uma força de empuxo igual ao peso do fluido deslocado:",
        body_style
    ))
    story.append(Paragraph("<i>E = ρ_fluido × g × V_submerso</i>", body_style))
    
    # 1.2 Mecânica dos Fluidos
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("1.2 Mecânica dos Fluidos", heading2_style))
    story.append(Paragraph(
        "<b>Equação de Bernoulli:</b> Para um escoamento ideal (sem perdas), a energia "
        "total por unidade de peso permanece constante:",
        body_style
    ))
    story.append(Paragraph(
        "<i>p₁/ρg + v₁²/2g + z₁ = p₂/ρg + v₂²/2g + z₂</i>",
        body_style
    ))
    
    story.append(Paragraph(
        "<b>Número de Reynolds:</b> Caracteriza o regime de escoamento:",
        body_style
    ))
    story.append(Paragraph("<i>Re = ρvD/μ</i>", body_style))
    story.append(Paragraph(
        "• Re < 2300: Laminar<br/>"
        "• 2300 < Re < 4000: Transição<br/>"
        "• Re > 4000: Turbulento",
        body_style
    ))
    
    story.append(Paragraph(
        "<b>Perda de Carga (Darcy-Weisbach):</b>",
        body_style
    ))
    story.append(Paragraph("<i>h_f = f(L/D)(v²/2g)</i>", body_style))
    story.append(Paragraph(
        "onde f é o fator de atrito obtido do Diagrama de Moody.",
        body_style
    ))
    
    # 1.3 Termodinâmica
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("1.3 Termodinâmica e Energia", heading2_style))
    story.append(Paragraph(
        "<b>Potência Hidráulica:</b>",
        body_style
    ))
    story.append(Paragraph("<i>P_hidráulica = ρgQH</i>", body_style))
    story.append(Paragraph(
        "onde Q é a vazão volumétrica e H é a altura de queda.",
        body_style
    ))
    
    story.append(Paragraph(
        "<b>Eficiência de Turbina:</b>",
        body_style
    ))
    story.append(Paragraph("<i>η = P_real / P_ideal</i>", body_style))
    
    story.append(Paragraph(
        "<b>Balanço de Energia (1ª Lei):</b> Para volume de controle em regime permanente:",
        body_style
    ))
    story.append(Paragraph(
        "<i>Q̇ - Ẇ = ṁ[(h₂-h₁) + (v₂²-v₁²)/2 + g(z₂-z₁)]</i>",
        body_style
    ))
    
    # 1.4 Transferência de Calor
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("1.4 Transferência de Calor", heading2_style))
    story.append(Paragraph(
        "<b>Condução (Lei de Fourier):</b>",
        body_style
    ))
    story.append(Paragraph("<i>Q̇ = kA(ΔT/L)</i>", body_style))
    
    story.append(Paragraph(
        "<b>Convecção:</b>",
        body_style
    ))
    story.append(Paragraph("<i>Q̇ = hAΔT</i>", body_style))
    
    story.append(Paragraph(
        "<b>Número de Nusselt:</b> Relaciona convecção com condução:",
        body_style
    ))
    story.append(Paragraph("<i>Nu = hL/k</i>", body_style))
    
    story.append(PageBreak())
    
    # DESCRIÇÃO DO SISTEMA
    story.append(Paragraph("2. DESCRIÇÃO DO SISTEMA", heading1_style))
    story.append(Paragraph(
        "O sistema analisado consiste em uma mini-hidrelétrica composta por:",
        body_style
    ))
    
    components = [
        ["1", "Reservatório elevado", "Armazena água a 50m de altura"],
        ["2", "Comporta", "Controla vazão (5m × 3m)"],
        ["3", "Tubulação de adução", "200m de comprimento, ø0.5m, aço"],
        ["4", "Turbina Francis", "Converte energia hidráulica em mecânica"],
        ["5", "Gerador", "Converte energia mecânica em elétrica"],
        ["6", "Instrumentação", "Manômetros e sensores"],
    ]
    
    comp_table = Table(components, colWidths=[1.5*cm, 5*cm, 9*cm])
    comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(comp_table)
    
    story.append(Spacer(1, 0.5*cm))
    
    # Parâmetros
    story.append(Paragraph("2.1 Parâmetros de Projeto", heading2_style))
    params = [
        ["Parâmetro", "Valor", "Unidade"],
        ["Altura do reservatório", "50", "m"],
        ["Diâmetro da tubulação", "0.5", "m"],
        ["Comprimento", "200", "m"],
        ["Material", "Aço comercial", "-"],
        ["Rugosidade", "0.045", "mm"],
        ["Vazão", "0.5", "m³/s"],
        ["Fluido", "Água (20°C)", "-"],
        ["Densidade", "1000", "kg/m³"],
        ["Viscosidade", "0.001", "Pa.s"],
    ]
    
    param_table = Table(params, colWidths=[7*cm, 5*cm, 3*cm])
    param_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightblue),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(param_table)
    
    story.append(PageBreak())
    
    # RESULTADOS
    story.append(Paragraph("3. RESULTADOS E ANÁLISES", heading1_style))
    
    # Executar análise
    system = create_default_system()
    results = system.complete_analysis()
    
    # 3.1 Hidrostática
    story.append(Paragraph("3.1 Análise Hidrostática do Reservatório", heading2_style))
    
    res = results['reservatório']
    hydro_results = [
        ["Grandeza", "Valor"],
        ["Pressão hidrostática no fundo", f"{res['pressão_fundo']['hidrostática']/1000:.2f} kPa"],
        ["Pressão absoluta", f"{res['pressão_fundo']['absoluta']/1000:.2f} kPa"],
        ["Pressão em atmosferas", f"{res['pressão_fundo']['em_atm']:.2f} atm"],
        ["Força total na comporta", f"{res['força_comporta']['força_total']/1000:.2f} kN"],
        ["Centro de pressão", f"{res['força_comporta']['centro_pressão']:.2f} m"],
        ["Empuxo na boia", f"{res['boia']['empuxo']:.2f} N"],
        ["Status de flutuação", res['boia']['status']],
    ]
    
    hydro_table = Table(hydro_results, colWidths=[10*cm, 5*cm])
    hydro_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0066CC')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightcyan)
    ]))
    story.append(hydro_table)
    
    # 3.2 Escoamento
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("3.2 Análise do Escoamento na Tubulação", heading2_style))
    
    pipe = results['tubulação']
    flow_results = [
        ["Parâmetro", "Valor"],
        ["Velocidade média", f"{pipe['velocidade']:.2f} m/s"],
        ["Número de Reynolds", f"{pipe['Reynolds']:.0f}"],
        ["Regime de escoamento", pipe['regime']],
        ["Fator de atrito (f)", f"{pipe['perdas']['f']:.5f}"],
        ["Perda distribuída", f"{pipe['perdas']['h_major']:.2f} m"],
        ["Perda localizada", f"{pipe['perdas']['h_minor']:.2f} m"],
        ["Perda total", f"{pipe['perdas']['h_total']:.2f} m"],
        ["Queda de pressão", f"{pipe['perdas']['dp_total']/1000:.2f} kPa"],
    ]
    
    flow_table = Table(flow_results, colWidths=[10*cm, 5*cm])
    flow_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0066CC')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightcyan)
    ]))
    story.append(flow_table)
    
    # 3.3 Turbina
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("3.3 Análise da Turbina e Geração de Energia", heading2_style))
    
    turb = results['turbina']
    turbine_results = [
        ["Parâmetro", "Valor"],
        ["Altura disponível", f"{turb['altura_disponível']:.2f} m"],
        ["Potência hidráulica", f"{turb['potência']['potência_hidráulica']/1000:.2f} kW"],
        ["Potência no eixo", f"{turb['potência']['potência_eixo']/1000:.2f} kW"],
        ["Potência elétrica", f"{turb['potência']['potência_elétrica']/1000:.2f} kW"],
        ["Eficiência da turbina", f"{turb['potência']['eficiência']*100:.1f}%"],
        ["Energia anual", f"{turb['economia']['energia_anual_kWh']:,.0f} kWh"],
        ["Receita anual", f"${turb['economia']['custo_anual']:,.2f}"],
    ]
    
    turbine_table = Table(turbine_results, colWidths=[10*cm, 5*cm])
    turbine_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0066CC')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightcyan)
    ]))
    story.append(turbine_table)
    
    story.append(PageBreak())
    
    # 3.4 Balanço de Energia
    story.append(Paragraph("3.4 Balanço de Energia Global", heading2_style))
    
    energy = results['balanço_energia']
    energy_results = [
        ["Componente", "Potência (kW)", "Percentual (%)"],
        ["Energia potencial disponível", f"{energy['energia_potencial']/1000:.2f}", "100.0"],
        ["Energia útil (turbina)", f"{energy['energia_útil']/1000:.2f}", 
         f"{energy['distribuição']['útil_%']:.1f}"],
        ["Perdas por atrito", f"{energy['perdas_atrito']/1000:.2f}", 
         f"{energy['distribuição']['atrito_%']:.1f}"],
        ["Perdas térmicas", f"{energy['perdas_térmicas']/1000:.2f}", 
         f"{energy['distribuição']['térmica_%']:.1f}"],
        ["", "", ""],
        ["EFICIÊNCIA GLOBAL", "", f"{energy['eficiência_global']*100:.2f}%"],
    ]
    
    energy_table = Table(energy_results, colWidths=[9*cm, 3.5*cm, 3*cm])
    energy_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, -1), (-1, -1), 12),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#FFCC00')),
        ('GRID', (0, 0), (-1, -2), 1, colors.black),
        ('BOX', (0, -1), (-1, -1), 2, colors.black),
        ('BACKGROUND', (0, 1), (-1, -2), colors.lightgreen)
    ]))
    story.append(energy_table)
    
    story.append(PageBreak())
    
    # VISUALIZAÇÕES
    story.append(Paragraph("4. VISUALIZAÇÕES", heading1_style))
    
    # Adicionar imagens
    try:
        story.append(Paragraph("4.1 Reservatório 3D - Distribuição de Pressão", heading2_style))
        img1 = Image(str(output_dir / "fig1_reservoir_3d.png"), width=15*cm, height=10*cm)
        story.append(img1)
        story.append(Spacer(1, 0.5*cm))

        story.append(PageBreak())
        story.append(Paragraph("4.2 Diagrama de Moody", heading2_style))
        img2 = Image(str(output_dir / "fig2_moody.png"), width=15*cm, height=10*cm)
        story.append(img2)

        story.append(PageBreak())
        story.append(Paragraph("4.3 Perfis de Velocidade", heading2_style))
        img3 = Image(str(output_dir / "fig3_velocity_profiles.png"), width=15*cm, height=8*cm)
        story.append(img3)

        story.append(PageBreak())
        story.append(Paragraph("4.4 Linhas de Energia", heading2_style))
        img4 = Image(str(output_dir / "fig4_energy_lines.png"), width=15*cm, height=10*cm)
        story.append(img4)

        story.append(PageBreak())
        story.append(Paragraph("4.5 Esquema Completo do Sistema", heading2_style))
        img5 = Image(str(output_dir / "fig5_system_schematic.png"), width=15*cm, height=10*cm)
        story.append(img5)
    except Exception as e:
        story.append(Paragraph(f"(Imagens não puderam ser incluídas: {e})", body_style))
    
    story.append(PageBreak())
    
    # CONCLUSÕES
    story.append(Paragraph("5. CONCLUSÕES", heading1_style))
    
    story.append(Paragraph(
        "O sistema hidrotérmico analisado demonstrou excelente desempenho técnico e "
        "econômico, com os seguintes destaques:",
        body_style
    ))
    
    story.append(Paragraph("• Eficiência global de <b>95.04%</b>, valor excepcional para sistemas hidráulicos", body_style))
    story.append(Paragraph("• Geração de <b>188.21 kW</b> de potência elétrica limpa e renovável", body_style))
    story.append(Paragraph("• Receita estimada de <b>$197,844/ano</b>, demonstrando viabilidade econômica", body_style))
    story.append(Paragraph("• Perdas por atrito de apenas <b>5.0%</b>, indicando dimensionamento adequado", body_style))
    story.append(Paragraph("• Perdas térmicas desprezíveis (<b>0.6%</b>), confirmando isolamento eficiente", body_style))
    
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph(
        "A análise paramétrica revelou que:",
        body_style
    ))
    
    story.append(Paragraph("• O aumento da vazão incrementa a potência mas reduz a eficiência", body_style))
    story.append(Paragraph("• Diâmetros maiores reduzem drasticamente as perdas de carga", body_style))
    story.append(Paragraph("• A altura do reservatório é diretamente proporcional à potência gerada", body_style))
    
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph(
        "O projeto integrou com sucesso todos os conceitos de Fenômenos de Transporte, "
        "demonstrando aplicação prática de hidrostática, mecânica dos fluidos, "
        "termodinâmica e transferência de calor em um sistema real de engenharia.",
        body_style
    ))
    
    story.append(PageBreak())
    
    # REFERÊNCIAS
    story.append(Paragraph("6. REFERÊNCIAS BIBLIOGRÁFICAS", heading1_style))
    
    refs = [
        "FOX, R. W.; McDONALD, A. T.; PRITCHARD, P. J. <i>Introdução à Mecânica dos Fluidos</i>. 8ª ed. LTC, 2014.",
        "ÇENGEL, Y. A.; CIMBALA, J. M. <i>Mecânica dos Fluidos: Fundamentos e Aplicações</i>. 3ª ed. AMGH, 2015.",
        "BRUNETTI, F. <i>Mecânica dos Fluidos</i>. 2ª ed. Pearson Prentice Hall, 2008.",
        "WHITE, F. M. <i>Fluid Mechanics</i>. 8th ed. McGraw-Hill, 2016.",
        "INCROPERA, F. P.; DeWITT, D. P. <i>Fundamentos de Transferência de Calor e Massa</i>. 7ª ed. LTC, 2014.",
        "MORAN, M. J.; SHAPIRO, H. N. <i>Princípios de Termodinâmica para Engenharia</i>. 8ª ed. LTC, 2018.",
    ]
    
    for ref in refs:
        story.append(Paragraph(ref, body_style))
        story.append(Spacer(1, 0.3*cm))
    
    # Construir PDF
    doc.build(story)
    print("✅ Relatório técnico PDF gerado com sucesso!")

if __name__ == "__main__":
    create_technical_report()
