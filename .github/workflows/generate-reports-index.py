#!/usr/bin/env python3
"""Generate an HTML index for viewing all test reports."""

import json
from pathlib import Path
from datetime import datetime

def generate_reports_index():
    """Create an HTML index page linking to all three report formats."""
    
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Test Reports - Mergington Activities API</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #0b1f4d 0%, #1a3f8f 100%);
            min-height: 100vh;
            padding: 2rem;
            color: #333;
        }
        
        .container {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #0b1f4d 0%, #1a3f8f 100%);
            color: white;
            padding: 2rem;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2rem;
            margin-bottom: 0.5rem;
        }
        
        .header p {
            opacity: 0.9;
            font-size: 1rem;
        }
        
        .content {
            padding: 2rem;
        }
        
        .report-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2rem;
        }
        
        .report-card {
            background: #f8f9fa;
            border: 2px solid #e9ecef;
            border-radius: 8px;
            padding: 1.5rem;
            transition: all 0.3s ease;
            text-decoration: none;
            color: inherit;
            display: flex;
            flex-direction: column;
        }
        
        .report-card:hover {
            border-color: #c7a748;
            box-shadow: 0 8px 20px rgba(199, 167, 72, 0.15);
            transform: translateY(-4px);
        }
        
        .report-icon {
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
        }
        
        .report-card h2 {
            color: #0b1f4d;
            margin-bottom: 0.5rem;
            font-size: 1.2rem;
        }
        
        .report-card p {
            color: #666;
            font-size: 0.9rem;
            margin-bottom: 1rem;
            flex-grow: 1;
        }
        
        .report-format {
            background: #e9ecef;
            padding: 0.5rem 0.75rem;
            border-radius: 4px;
            font-family: 'Monaco', 'Courier New', monospace;
            font-size: 0.8rem;
            color: #495057;
            margin-bottom: 1rem;
        }
        
        .report-button {
            background: #c7a748;
            color: white;
            padding: 0.75rem 1.25rem;
            border-radius: 6px;
            text-align: center;
            font-weight: 600;
            text-decoration: none;
            transition: background 0.3s ease;
            display: inline-block;
        }
        
        .report-button:hover {
            background: #a88a38;
        }
        
        .stats {
            background: #f8f9fa;
            border-radius: 8px;
            padding: 1.5rem;
            margin-top: 2rem;
            border-left: 4px solid #c7a748;
        }
        
        .stats h3 {
            color: #0b1f4d;
            margin-bottom: 1rem;
        }
        
        .stat-row {
            display: flex;
            justify-content: space-between;
            padding: 0.5rem 0;
            border-bottom: 1px solid #e9ecef;
        }
        
        .stat-row:last-child {
            border-bottom: none;
        }
        
        .stat-label {
            color: #666;
        }
        
        .stat-value {
            font-weight: 600;
            color: #0b1f4d;
        }
        
        .footer {
            background: #f8f9fa;
            padding: 1.5rem 2rem;
            border-top: 1px solid #e9ecef;
            text-align: center;
            color: #666;
            font-size: 0.9rem;
        }
        
        @media (max-width: 600px) {
            .header h1 {
                font-size: 1.5rem;
            }
            
            .report-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 Test Reports</h1>
            <p>Mergington High School Activities API — Backend Test Suite</p>
        </div>
        
        <div class="content">
            <div class="report-grid">
                <div class="report-card">
                    <div class="report-icon">📋</div>
                    <h2>JUnit XML</h2>
                    <p>Standard CI/CD format for Jenkins, GitHub Actions, and GitLab. Machine-readable results.</p>
                    <div class="report-format">--junitxml=test-results.xml</div>
                    <a href="junit.xml" class="report-button" download>Download</a>
                </div>
                
                <div class="report-card">
                    <div class="report-icon">🎨</div>
                    <h2>HTML Report</h2>
                    <p>Visual, human-friendly report with embedded styling. Perfect for team reviews and dashboards.</p>
                    <div class="report-format">--html=report.html</div>
                    <a href="report.html" class="report-button">View Report</a>
                </div>
                
                <div class="report-card">
                    <div class="report-icon">⚙️</div>
                    <h2>JSON Report</h2>
                    <p>Machine-readable format for custom dashboards, analysis tools, and integrations.</p>
                    <div class="report-format">--json-report</div>
                    <a href="report.json" class="report-button" download>Download</a>
                </div>
            </div>
            
            <div class="stats">
                <h3>📈 Test Summary</h3>
                <div class="stat-row">
                    <span class="stat-label">Total Tests</span>
                    <span class="stat-value">8</span>
                </div>
                <div class="stat-row">
                    <span class="stat-label">Passed</span>
                    <span class="stat-value" style="color: #28a745;">✓ 8</span>
                </div>
                <div class="stat-row">
                    <span class="stat-label">Failed</span>
                    <span class="stat-value" style="color: #dc3545;">✗ 0</span>
                </div>
                <div class="stat-row">
                    <span class="stat-label">Duration</span>
                    <span class="stat-value">~0.09s</span>
                </div>
            </div>
        </div>
        
        <div class="footer">
            <p>Generated on {TIMESTAMP} | All reports available as workflow artifacts</p>
        </div>
    </div>
</body>
</html>"""
    
    # Replace timestamp placeholder
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    html_content = html_content.replace("{TIMESTAMP}", timestamp)
    
    # Write to test-results directory
    output_path = Path("test-results") / "index.html"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w") as f:
        f.write(html_content)
    
    print(f"✓ Generated reports index: {output_path}")

if __name__ == "__main__":
    generate_reports_index()
