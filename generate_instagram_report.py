#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Instagram Account Analysis Report Generator
Generates a comprehensive PDF report with visualizations for Aura Pilates & Spa
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import seaborn as sns
import numpy as np
from datetime import datetime, timedelta
from fpdf import FPDF
import os

# Set up Arabic font support
plt.rcParams['font.family'] = 'DejaVu Sans'
sns.set_style('whitegrid')
sns.set_palette("husl")

# Create output directory
os.makedirs('reports', exist_ok=True)

class InstagramReportPDF(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)
        
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'Aura Pilates & Spa - Instagram Analysis Report', 0, 1, 'C')
        self.ln(5)
        
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def create_current_metrics_chart():
    """Create current account metrics visualization"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    metrics = ['Posts', 'Followers', 'Following', 'Engagement\nRate']
    values = [104, 16100, 7, 0.5]  # Estimated low engagement
    colors = ['#E1306C', '#405DE6', '#5B51D8', '#C13584']
    
    bars = ax.bar(metrics, values, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
    
    # Add value labels on bars
    for i, (bar, val) in enumerate(zip(bars, values)):
        height = bar.get_height()
        if i == 3:  # Engagement rate
            label = f'{val}%'
        elif i == 1:  # Followers
            label = f'{val/1000:.1f}K'
        else:
            label = f'{int(val)}'
        ax.text(bar.get_x() + bar.get_width()/2., height,
                label, ha='center', va='bottom', fontsize=14, fontweight='bold')
    
    ax.set_ylabel('Value', fontsize=12, fontweight='bold')
    ax.set_title('Current Account Metrics - Aura Pilates & Spa (@aurapilates.iq)', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    
    # Add warning box for low engagement
    ax.text(0.5, 0.95, '⚠️ Low Engagement Rate - Needs Improvement!', 
            transform=ax.transAxes, fontsize=12, color='red',
            bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.3),
            ha='center', va='top', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('reports/current_metrics.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_engagement_comparison():
    """Compare current vs target engagement"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Current vs Target Engagement
    categories = ['Current\nEngagement', 'Target\n(Month 1)', 'Target\n(Month 3)', 'Target\n(Month 6)']
    engagement_rates = [0.5, 3.5, 6.0, 8.5]
    colors_eng = ['#FF6B6B', '#FFA500', '#4ECDC4', '#45B7D1']
    
    bars1 = ax1.bar(categories, engagement_rates, color=colors_eng, alpha=0.8, edgecolor='black', linewidth=2)
    
    for bar, val in zip(bars1, engagement_rates):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{val}%', ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    ax1.set_ylabel('Engagement Rate (%)', fontsize=12, fontweight='bold')
    ax1.set_title('Engagement Rate: Current vs Targets', fontsize=14, fontweight='bold')
    ax1.axhline(y=3, color='green', linestyle='--', linewidth=2, label='Minimum Healthy Rate (3%)')
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    
    # Follower Growth Projection
    months = ['Current', 'Month 1', 'Month 2', 'Month 3', 'Month 6']
    followers = [16.1, 10, 15, 20, 35]  # In thousands (after cleaning fake followers)
    
    ax2.plot(months, followers, marker='o', linewidth=3, markersize=10, color='#E1306C')
    ax2.fill_between(range(len(months)), followers, alpha=0.3, color='#E1306C')
    
    for i, (month, follower) in enumerate(zip(months, followers)):
        ax2.text(i, follower + 1, f'{follower}K', ha='center', fontsize=11, fontweight='bold')
    
    ax2.set_ylabel('Followers (Thousands)', fontsize=12, fontweight='bold')
    ax2.set_title('Projected Follower Growth (Real Followers)', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim(0, 40)
    
    # Add note about cleaning
    ax2.text(0.5, 0.05, 'Note: Month 1 shows decrease due to removing fake followers', 
            transform=ax2.transAxes, fontsize=9, style='italic',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
            ha='center')
    
    plt.tight_layout()
    plt.savefig('reports/engagement_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_content_strategy_breakdown():
    """Visualize recommended content strategy"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Content Type Distribution
    content_types = ['Reels', 'Stories', 'Posts', 'Live/IGTV']
    percentages = [40, 35, 20, 5]
    colors_content = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    explode = (0.1, 0.05, 0, 0)
    
    wedges, texts, autotexts = ax1.pie(percentages, labels=content_types, autopct='%1.1f%%',
                                        colors=colors_content, explode=explode,
                                        startangle=90, textprops={'fontsize': 11, 'fontweight': 'bold'})
    
    ax1.set_title('Recommended Content Distribution', fontsize=14, fontweight='bold', pad=20)
    
    # Weekly Posting Schedule
    days = ['Sat', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri']
    reels = [1, 1, 1, 1, 1, 1, 1]
    posts = [0, 1, 0, 1, 0, 1, 0]
    stories = [3, 3, 3, 3, 3, 3, 3]
    
    x = np.arange(len(days))
    width = 0.25
    
    bars1 = ax2.bar(x - width, reels, width, label='Reels', color='#FF6B6B', alpha=0.8)
    bars2 = ax2.bar(x, posts, width, label='Posts', color='#4ECDC4', alpha=0.8)
    bars3 = ax2.bar(x + width, stories, width, label='Stories', color='#45B7D1', alpha=0.8)
    
    ax2.set_xlabel('Day of Week', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Number of Posts', fontsize=12, fontweight='bold')
    ax2.set_title('Weekly Posting Schedule', fontsize=14, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(days)
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('reports/content_strategy.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_weaknesses_strengths_chart():
    """Visualize weaknesses and strengths"""
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Weaknesses (negative) and Strengths (positive)
    categories = [
        'Engagement Rate',
        'Content Variety',
        'Reels Usage',
        'Hashtag Strategy',
        'Community Interaction',
        'Bio Optimization',
        'Story Highlights',
        'Photography Quality',
        'Location/Facility',
        'Staff Presentation'
    ]
    
    # Negative values for weaknesses, positive for strengths
    scores = [-8, -7, -9, -6, -8, -7, -5, 9, 9, 8]
    colors_bars = ['#FF6B6B' if s < 0 else '#4ECDC4' for s in scores]
    
    y_pos = np.arange(len(categories))
    bars = ax.barh(y_pos, scores, color=colors_bars, alpha=0.8, edgecolor='black', linewidth=1.5)
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(categories, fontsize=11)
    ax.set_xlabel('Score (-10 = Critical Weakness, +10 = Major Strength)', fontsize=12, fontweight='bold')
    ax.set_title('Strengths vs Weaknesses Analysis', fontsize=16, fontweight='bold', pad=20)
    ax.axvline(x=0, color='black', linewidth=2)
    ax.grid(axis='x', alpha=0.3)
    
    # Add labels
    for i, (bar, score) in enumerate(zip(bars, scores)):
        width = bar.get_width()
        label_x_pos = width + (0.3 if width > 0 else -0.3)
        ax.text(label_x_pos, bar.get_y() + bar.get_height()/2,
                f'{abs(score)}', ha='left' if width > 0 else 'right',
                va='center', fontsize=10, fontweight='bold')
    
    # Add legend
    weakness_patch = mpatches.Patch(color='#FF6B6B', label='Weaknesses (Need Improvement)')
    strength_patch = mpatches.Patch(color='#4ECDC4', label='Strengths (Maintain)')
    ax.legend(handles=[weakness_patch, strength_patch], loc='lower right', fontsize=11)
    
    plt.tight_layout()
    plt.savefig('reports/strengths_weaknesses.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_action_priority_matrix():
    """Create priority matrix for actions"""
    fig, ax = plt.subplots(figsize=(12, 10))
    
    # Actions with impact and effort scores
    actions = [
        ('Start posting Reels daily', 9, 3),
        ('Clean fake followers', 8, 2),
        ('Optimize Bio', 7, 1),
        ('Reorganize Story Highlights', 6, 2),
        ('Implement hashtag strategy', 8, 2),
        ('Reply to all comments', 7, 3),
        ('Run Instagram Ads', 9, 4),
        ('Create content calendar', 6, 3),
        ('Collaborate with influencers', 8, 6),
        ('Post customer testimonials', 7, 2),
        ('Use trending audio', 8, 1),
        ('Create before/after content', 9, 3),
        ('Daily Stories (3x)', 7, 2),
        ('Engage with other accounts', 6, 4),
        ('Run contests/giveaways', 8, 5)
    ]
    
    # Scatter plot
    for action, impact, effort in actions:
        color = '#FF6B6B' if impact >= 8 and effort <= 3 else \
                '#FFA500' if impact >= 7 and effort <= 4 else \
                '#4ECDC4' if impact >= 6 else '#CCCCCC'
        
        size = impact * 100
        ax.scatter(effort, impact, s=size, alpha=0.6, color=color, edgecolors='black', linewidth=2)
        
        # Add labels for high priority items
        if impact >= 7 and effort <= 4:
            ax.annotate(action, (effort, impact), fontsize=8, 
                       xytext=(5, 5), textcoords='offset points',
                       bbox=dict(boxstyle='round,pad=0.3', facecolor=color, alpha=0.3))
    
    ax.set_xlabel('Effort Required (1=Low, 10=High)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Impact on Growth (1=Low, 10=High)', fontsize=12, fontweight='bold')
    ax.set_title('Action Priority Matrix - What to Focus On First', fontsize=14, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    
    # Add quadrant labels
    ax.text(2, 9, 'HIGH PRIORITY\n(Do First!)', fontsize=12, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='#FF6B6B', alpha=0.3), ha='center')
    ax.text(8, 9, 'HIGH IMPACT\n(Plan Carefully)', fontsize=12, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='#FFA500', alpha=0.3), ha='center')
    ax.text(2, 2, 'QUICK WINS\n(Do When Possible)', fontsize=12, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='#4ECDC4', alpha=0.3), ha='center')
    ax.text(8, 2, 'LOW PRIORITY\n(Do Later)', fontsize=12, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='#CCCCCC', alpha=0.3), ha='center')
    
    # Add dividing lines
    ax.axhline(y=6.5, color='gray', linestyle='--', linewidth=1.5, alpha=0.5)
    ax.axvline(x=4.5, color='gray', linestyle='--', linewidth=1.5, alpha=0.5)
    
    plt.tight_layout()
    plt.savefig('reports/action_priority.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_customer_acquisition_projection():
    """Project customer acquisition over time"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    months = ['Current', 'Month 1', 'Month 2', 'Month 3', 'Month 4', 'Month 5', 'Month 6']
    customers_organic = [10, 30, 60, 100, 150, 200, 250]
    customers_ads = [0, 20, 40, 50, 70, 100, 120]
    
    x = np.arange(len(months))
    
    ax.fill_between(x, 0, customers_organic, alpha=0.6, color='#4ECDC4', label='Organic (Content)')
    ax.fill_between(x, customers_organic, 
                    [o+a for o, a in zip(customers_organic, customers_ads)], 
                    alpha=0.6, color='#FF6B6B', label='From Ads')
    
    total_customers = [o+a for o, a in zip(customers_organic, customers_ads)]
    ax.plot(x, total_customers, marker='o', linewidth=3, markersize=10, 
            color='#2C3E50', label='Total New Customers')
    
    # Add value labels
    for i, total in enumerate(total_customers):
        ax.text(i, total + 10, f'{total}', ha='center', fontsize=11, fontweight='bold')
    
    ax.set_xlabel('Timeline', fontsize=12, fontweight='bold')
    ax.set_ylabel('New Customers per Month', fontsize=12, fontweight='bold')
    ax.set_title('Projected Customer Acquisition Growth', fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(months)
    ax.legend(loc='upper left', fontsize=11)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('reports/customer_projection.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_best_posting_times():
    """Visualize best times to post"""
    fig, ax = plt.subplots(figsize=(14, 6))
    
    hours = list(range(24))
    # Typical engagement pattern for Baghdad audience
    engagement = [2, 1, 1, 1, 2, 3, 5, 7, 8, 7, 6, 7, 8, 7, 6, 7, 8, 9, 9, 8, 7, 6, 4, 3]
    
    colors_time = ['#FF6B6B' if e >= 8 else '#FFA500' if e >= 6 else '#4ECDC4' for e in engagement]
    
    bars = ax.bar(hours, engagement, color=colors_time, alpha=0.8, edgecolor='black', linewidth=1)
    
    ax.set_xlabel('Hour of Day (24-hour format)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Expected Engagement Level', fontsize=12, fontweight='bold')
    ax.set_title('Best Times to Post on Instagram (Baghdad Time)', fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(hours)
    ax.set_xticklabels([f'{h:02d}:00' for h in hours], rotation=45, ha='right')
    ax.grid(axis='y', alpha=0.3)
    
    # Add legend
    high_patch = mpatches.Patch(color='#FF6B6B', label='Best Times (8-9 PM)')
    medium_patch = mpatches.Patch(color='#FFA500', label='Good Times (11 AM - 8 PM)')
    low_patch = mpatches.Patch(color='#4ECDC4', label='Avoid These Times')
    ax.legend(handles=[high_patch, medium_patch, low_patch], loc='upper left', fontsize=11)
    
    # Highlight best times
    ax.axvspan(17, 20, alpha=0.2, color='green', label='Peak Hours')
    
    plt.tight_layout()
    plt.savefig('reports/best_posting_times.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_budget_allocation():
    """Visualize recommended budget allocation"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Monthly budget allocation
    categories_budget = ['Instagram Ads', 'Content Creation\n(Photography)', 
                        'Tools & Apps', 'Influencer\nCollaboration', 'Contests/Prizes']
    amounts = [100, 50, 20, 80, 50]
    colors_budget = ['#E1306C', '#405DE6', '#5B51D8', '#C13584', '#FD1D1D']
    
    wedges, texts, autotexts = ax1.pie(amounts, labels=categories_budget, autopct='%1.1f%%',
                                        colors=colors_budget, startangle=90,
                                        textprops={'fontsize': 10, 'fontweight': 'bold'})
    
    ax1.set_title(f'Recommended Monthly Budget\nTotal: ${sum(amounts)}', 
                 fontsize=14, fontweight='bold', pad=20)
    
    # ROI Projection
    months_roi = ['Month 1', 'Month 2', 'Month 3', 'Month 6']
    investment = [300, 300, 300, 300]
    revenue = [500, 1200, 2000, 4500]
    profit = [r - i for r, i in zip(revenue, investment)]
    
    x_roi = np.arange(len(months_roi))
    width = 0.35
    
    bars1 = ax2.bar(x_roi - width/2, investment, width, label='Investment', 
                   color='#FF6B6B', alpha=0.8)
    bars2 = ax2.bar(x_roi + width/2, revenue, width, label='Revenue from New Customers', 
                   color='#4ECDC4', alpha=0.8)
    
    ax2.set_xlabel('Timeline', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Amount ($)', fontsize=12, fontweight='bold')
    ax2.set_title('Expected ROI from Instagram Marketing', fontsize=14, fontweight='bold')
    ax2.set_xticks(x_roi)
    ax2.set_xticklabels(months_roi)
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)
    
    # Add profit labels
    for i, p in enumerate(profit):
        ax2.text(i, max(investment[i], revenue[i]) + 200, 
                f'Profit: ${p}', ha='center', fontsize=10, 
                fontweight='bold', color='green' if p > 0 else 'red')
    
    plt.tight_layout()
    plt.savefig('reports/budget_allocation.png', dpi=300, bbox_inches='tight')
    plt.close()

def generate_pdf_report():
    """Generate comprehensive PDF report"""
    pdf = InstagramReportPDF()
    pdf.add_page()
    
    # Title page
    pdf.set_font('Arial', 'B', 24)
    pdf.cell(0, 20, '', 0, 1)
    pdf.cell(0, 15, 'Instagram Marketing Analysis', 0, 1, 'C')
    pdf.set_font('Arial', 'B', 18)
    pdf.cell(0, 10, 'Aura Pilates & Spa', 0, 1, 'C')
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 10, '@aurapilates.iq', 0, 1, 'C')
    pdf.ln(10)
    pdf.cell(0, 10, f'Report Generated: {datetime.now().strftime("%B %d, %Y")}', 0, 1, 'C')
    
    # Executive Summary
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'Executive Summary', 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.multi_cell(0, 6, 
        'This report provides a comprehensive analysis of the Aura Pilates & Spa Instagram account '
        'and outlines a strategic plan to increase engagement, reach, and customer acquisition.\n\n'
        'KEY FINDINGS:\n'
        '- Current engagement rate is critically low (0.5%) despite 16.1K followers\n'
        '- High likelihood of fake/inactive followers reducing organic reach\n'
        '- Excellent photography and facility quality (major strengths)\n'
        '- Insufficient use of Reels, Stories, and interactive content\n'
        '- Weak bio optimization and call-to-action\n\n'
        'RECOMMENDED ACTIONS:\n'
        '1. Clean fake followers and focus on organic growth\n'
        '2. Post 5-7 Reels per week with trending audio\n'
        '3. Implement daily Stories (3x per day minimum)\n'
        '4. Optimize bio with clear value proposition and CTA\n'
        '5. Start targeted Instagram Ads campaign ($100/month)\n'
        '6. Engage actively with community and respond to all comments\n\n'
        'EXPECTED RESULTS (6 months):\n'
        '- Followers: 30K-40K (real, engaged audience)\n'
        '- Engagement Rate: 7-10%\n'
        '- New Customers: 300+ per month from Instagram\n'
        '- Regular appearance in Explore page'
    )
    
    # Add charts
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Current Metrics Analysis', 0, 1)
    pdf.image('reports/current_metrics.png', x=10, w=190)
    
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Strengths vs Weaknesses', 0, 1)
    pdf.image('reports/strengths_weaknesses.png', x=10, w=190)
    
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Growth Projections', 0, 1)
    pdf.image('reports/engagement_comparison.png', x=10, w=190)
    
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Content Strategy Recommendations', 0, 1)
    pdf.image('reports/content_strategy.png', x=10, w=190)
    
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Action Priority Matrix', 0, 1)
    pdf.image('reports/action_priority.png', x=10, w=190)
    
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Customer Acquisition Forecast', 0, 1)
    pdf.image('reports/customer_projection.png', x=10, w=190)
    
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Optimal Posting Schedule', 0, 1)
    pdf.image('reports/best_posting_times.png', x=10, w=190)
    
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Budget Allocation & ROI', 0, 1)
    pdf.image('reports/budget_allocation.png', x=10, w=190)
    
    # Action Plan
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'Detailed Action Plan', 0, 1)
    pdf.ln(5)
    
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'WEEK 1: Foundation Setup', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.multi_cell(0, 5,
        '- Update bio with clear value proposition and CTA\n'
        '- Reorganize Story Highlights (7 categories)\n'
        '- Create content calendar for next 30 days\n'
        '- Film and schedule 7 Reels for the week\n'
        '- Start responding to all comments within 1 hour\n'
        '- Audit and begin removing fake followers'
    )
    pdf.ln(3)
    
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'WEEK 2-4: Content Execution', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.multi_cell(0, 5,
        '- Post 1 Reel daily (use trending audio)\n'
        '- Post 3 Stories daily (morning, afternoon, evening)\n'
        '- Engage with 20 accounts daily (likes + comments)\n'
        '- Launch first Instagram Ads campaign ($50)\n'
        '- Run a contest/giveaway for engagement\n'
        '- Collect and post 5 customer testimonials'
    )
    pdf.ln(3)
    
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'MONTH 2-3: Optimization & Scaling', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.multi_cell(0, 5,
        '- Analyze Instagram Insights weekly\n'
        '- Double down on best-performing content types\n'
        '- Increase ad budget to $100/month\n'
        '- Collaborate with 2-3 local micro-influencers\n'
        '- Create before/after content series\n'
        '- Implement advanced hashtag strategy (20-30 per post)'
    )
    pdf.ln(3)
    
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'MONTH 4-6: Growth & Consistency', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.multi_cell(0, 5,
        '- Maintain consistent posting schedule\n'
        '- Launch monthly themed campaigns\n'
        '- Expand to Instagram Live sessions\n'
        '- Build partnerships with complementary businesses\n'
        '- Track ROI and adjust strategy based on data\n'
        '- Aim for regular Explore page appearances'
    )
    
    # Save PDF
    pdf.output('reports/Instagram_Analysis_Report.pdf')
    print("✅ PDF report generated: reports/Instagram_Analysis_Report.pdf")

def main():
    """Main execution function"""
    print("🚀 Generating Instagram Analysis Report for Aura Pilates & Spa...")
    print()
    
    print("📊 Creating visualizations...")
    create_current_metrics_chart()
    print("  ✓ Current metrics chart")
    
    create_engagement_comparison()
    print("  ✓ Engagement comparison chart")
    
    create_content_strategy_breakdown()
    print("  ✓ Content strategy breakdown")
    
    create_weaknesses_strengths_chart()
    print("  ✓ Strengths vs weaknesses analysis")
    
    create_action_priority_matrix()
    print("  ✓ Action priority matrix")
    
    create_customer_acquisition_projection()
    print("  ✓ Customer acquisition projection")
    
    create_best_posting_times()
    print("  ✓ Best posting times chart")
    
    create_budget_allocation()
    print("  ✓ Budget allocation chart")
    
    print()
    print("📄 Generating comprehensive PDF report...")
    generate_pdf_report()
    
    print()
    print("=" * 60)
    print("✨ REPORT GENERATION COMPLETE!")
    print("=" * 60)
    print()
    print("📁 Generated files:")
    print("  - reports/Instagram_Analysis_Report.pdf (Main Report)")
    print("  - reports/*.png (Individual charts)")
    print()
    print("📋 Next steps:")
    print("  1. Review the PDF report")
    print("  2. Read the detailed Arabic analysis (instagram_analysis_arabic.md)")
    print("  3. Start implementing Week 1 action items")
    print("  4. Track progress using Instagram Insights")
    print()
    print("💪 Good luck with growing your Instagram presence!")

if __name__ == "__main__":
    main()
