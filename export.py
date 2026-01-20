import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO
from datetime import datetime
import os
from typing import List

# Flag for which PDF library is available
WEASYPRINT_AVAILABLE = False
REPORTLAB_AVAILABLE = False

# Try to import ReportLab first (more portable)
try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, PageBreak
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False

# Try to import WeasyPrint (requires system dependencies)
try:
    from weasyprint import HTML, CSS
    WEASYPRINT_AVAILABLE = True
except (ImportError, OSError):
    WEASYPRINT_AVAILABLE = False

def export_to_excel(data: List[dict]) -> str:
    """
    Export weather data to Excel file
    
    Args:
        data: List of weather data dictionaries
    
    Returns:
        Path to generated Excel file
    """
    try:
        # Create DataFrame
        df = pd.DataFrame(data)
        
        # Select relevant columns
        df = df[['timestamp', 'temperature', 'humidity', 'latitude', 'longitude']]
        
        # Format output
        output_path = "weather_data.xlsx"
        
        with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Weather Data', index=False)
            
            # Format the worksheet
            worksheet = writer.sheets['Weather Data']
            for column in worksheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(cell.value)
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[column_letter].width = adjusted_width
        
        print(f"Excel file created: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"Error creating Excel file: {str(e)}")
        raise

def export_to_pdf(data: List[dict]) -> str:
    """
    Export weather data with chart to PDF
    Uses WeasyPrint if available, falls back to ReportLab
    
    Args:
        data: List of weather data dictionaries
    
    Returns:
        Path to generated PDF file
    """
    if WEASYPRINT_AVAILABLE:
        return _export_to_pdf_weasyprint(data)
    elif REPORTLAB_AVAILABLE:
        return _export_to_pdf_reportlab(data)
    else:
        raise ImportError("Neither WeasyPrint nor ReportLab available. Please install: pip install weasyprint reportlab")

def _export_to_pdf_weasyprint(data: List[dict]) -> str:
    """Generate PDF using WeasyPrint"""
    try:
        # Create DataFrame
        df = pd.DataFrame(data)
        df = df[['timestamp', 'temperature', 'humidity']]
        
        # Convert timestamp to datetime
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')
        
        # Create figure with subplots
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Temperature chart
        ax1.plot(df['timestamp'], df['temperature'], marker='o', color='red', linewidth=2, label='Temperature (°C)')
        ax1.set_title('Temperature vs Time', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Time')
        ax1.set_ylabel('Temperature (°C)')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
        
        # Humidity chart
        ax2.plot(df['timestamp'], df['humidity'], marker='s', color='blue', linewidth=2, label='Humidity (%)')
        ax2.set_title('Humidity vs Time', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Time')
        ax2.set_ylabel('Humidity (%)')
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)
        
        plt.tight_layout()
        
        # Save chart as image
        chart_path = "chart.png"
        plt.savefig(chart_path, dpi=100, bbox_inches='tight')
        plt.close()
        
        # Create HTML for PDF
        location = "MeteoSwiss Location"
        date_range = f"{df['timestamp'].min().date()} to {df['timestamp'].max().date()}"
        
        html_content = f"""
        <html>
            <head>
                <style>
                    body {{
                        font-family: Arial, sans-serif;
                        margin: 40px;
                        color: #333;
                    }}
                    h1 {{
                        color: #1f77b4;
                        border-bottom: 3px solid #1f77b4;
                        padding-bottom: 10px;
                    }}
                    .metadata {{
                        background-color: #f0f0f0;
                        padding: 15px;
                        border-radius: 5px;
                        margin: 20px 0;
                    }}
                    .metadata-item {{
                        margin: 8px 0;
                        font-size: 14px;
                    }}
                    .chart {{
                        margin: 30px 0;
                        text-align: center;
                    }}
                    .chart img {{
                        max-width: 100%;
                        height: auto;
                    }}
                    table {{
                        width: 100%;
                        border-collapse: collapse;
                        margin-top: 20px;
                    }}
                    th {{
                        background-color: #1f77b4;
                        color: white;
                        padding: 12px;
                        text-align: left;
                    }}
                    td {{
                        padding: 10px;
                        border-bottom: 1px solid #ddd;
                    }}
                    tr:nth-child(even) {{
                        background-color: #f9f9f9;
                    }}
                </style>
            </head>
            <body>
                <h1>Weather Report</h1>
                
                <div class="metadata">
                    <div class="metadata-item"><strong>Location:</strong> {location}</div>
                    <div class="metadata-item"><strong>Date Range:</strong> {date_range}</div>
                    <div class="metadata-item"><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
                    <div class="metadata-item"><strong>Data Points:</strong> {len(df)}</div>
                </div>
                
                <h2>Temperature & Humidity Chart</h2>
                <div class="chart">
                    <img src="file://{os.path.abspath(chart_path)}" alt="Weather Chart">
                </div>
                
                <h2>Data Summary</h2>
                <table>
                    <tr>
                        <th>Timestamp</th>
                        <th>Temperature (°C)</th>
                        <th>Humidity (%)</th>
                    </tr>
        """
        
        # Add data rows
        for _, row in df.iterrows():
            html_content += f"""
                    <tr>
                        <td>{row['timestamp'].strftime('%Y-%m-%d %H:%M')}</td>
                        <td>{row['temperature']:.2f}</td>
                        <td>{row['humidity']:.2f}</td>
                    </tr>
            """
        
        html_content += """
                </table>
            </body>
        </html>
        """
        
        # Generate PDF
        output_path = "weather_report.pdf"
        HTML(string=html_content).write_pdf(output_path)
        
        # Clean up chart image
        if os.path.exists(chart_path):
            os.remove(chart_path)
        
        print(f"PDF file created: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"Error creating PDF file with WeasyPrint: {str(e)}")
        raise

def _export_to_pdf_reportlab(data: List[dict]) -> str:
    """Generate PDF using ReportLab (fallback)"""
    try:
        # Create DataFrame
        df = pd.DataFrame(data)
        df = df[['timestamp', 'temperature', 'humidity']]
        
        # Convert timestamp to datetime
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')
        
        # Create figure with subplots
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Temperature chart
        ax1.plot(df['timestamp'], df['temperature'], marker='o', color='red', linewidth=2, label='Temperature (°C)')
        ax1.set_title('Temperature vs Time', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Time')
        ax1.set_ylabel('Temperature (°C)')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
        
        # Humidity chart
        ax2.plot(df['timestamp'], df['humidity'], marker='s', color='blue', linewidth=2, label='Humidity (%)')
        ax2.set_title('Humidity vs Time', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Time')
        ax2.set_ylabel('Humidity (%)')
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)
        
        plt.tight_layout()
        
        # Save chart as image
        chart_path = "chart.png"
        plt.savefig(chart_path, dpi=100, bbox_inches='tight')
        plt.close()
        
        # Create PDF document
        output_path = "weather_report.pdf"
        doc = SimpleDocTemplate(output_path, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1f77b4'),
            spaceAfter=30,
            alignment=TA_CENTER,
            borderPadding=10,
            borderBottomColor=colors.HexColor('#1f77b4'),
            borderBottomWidth=2
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1f77b4'),
            spaceAfter=12,
            spaceBefore=12
        )
        
        # Title
        elements.append(Paragraph("Weather Report", title_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Metadata
        location = "MeteoSwiss Location"
        date_range = f"{df['timestamp'].min().date()} to {df['timestamp'].max().date()}"
        
        metadata_data = [
            ["Location:", location],
            ["Date Range:", date_range],
            ["Generated:", datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
            ["Data Points:", str(len(df))]
        ]
        
        metadata_table = Table(metadata_data, colWidths=[2*inch, 4*inch])
        metadata_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f0f0')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
        ]))
        elements.append(metadata_table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Chart heading
        elements.append(Paragraph("Temperature & Humidity Charts", heading_style))
        
        # Chart image
        if os.path.exists(chart_path):
            img = Image(chart_path, width=6*inch, height=4*inch)
            elements.append(img)
            elements.append(Spacer(1, 0.2*inch))
        
        # Data table heading
        elements.append(Paragraph("Data Summary", heading_style))
        
        # Data table
        table_data = [['Timestamp', 'Temperature (°C)', 'Humidity (%)']]
        for _, row in df.iterrows():
            table_data.append([
                row['timestamp'].strftime('%Y-%m-%d %H:%M'),
                f"{row['temperature']:.2f}",
                f"{row['humidity']:.2f}"
            ])
        
        data_table = Table(table_data, colWidths=[2*inch, 2*inch, 2*inch])
        data_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f77b4')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
        ]))
        elements.append(data_table)
        
        # Build PDF
        doc.build(elements)
        
        # Clean up chart image
        if os.path.exists(chart_path):
            os.remove(chart_path)
        
        print(f"PDF file created: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"Error creating PDF file with ReportLab: {str(e)}")
        raise
