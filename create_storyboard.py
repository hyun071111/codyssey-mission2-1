from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from reportlab.lib import colors
import os

# Create PDF
pdf_path = "storyboard_travelhanot.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=A4, rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=30)

styles = getSampleStyleSheet()
story = []

# Title
from reportlab.lib.styles import ParagraphStyle
title_style = ParagraphStyle(name='Title', fontSize=20, spaceAfter=20, alignment=1)
story.append(Paragraph("스토리보드 & 프로덕션 리포트", title_style))
story.append(Spacer(1, 10))

# Service Identity
story.append(Paragraph("[서비스 정체성]", styles['Heading2']))
story.append(Paragraph(
    "<b>서비스 이름:</b> 여행한컷<br/>"
    "<b>한 줄 소개:</b> 처음 가는 동네에서 오늘 뭘 할지 3개만 골라 주는 서비스<br/>"
    "<b>톤앤매너:</b> 친구가 옆에서 알려 주는 말투. 느낌표를 쓰지 않고 권유형으로 끝냄. 색은 저채도 초록과 모래색<br/>"
    "<b>USP (고객 맞춤형 차별점):</b> AI가 분석한 나만의 여행 취향을 3초 만에 추천<br/>"
    "<b>캠페인 목표:</b> 서비스 인지 확보 및 전환 유도 (인지 → 체험 → 리텐션)<br/>"
    "<b>스토리라인 구조:</b> 기승전결 (문제 제시 → 전개 → 전환 → 해결)",
    styles['Normal']))
story.append(Spacer(1, 15))

# Scenes
for i in range(1, 5):
    story.append(Paragraph(f"[씬 {i}]", styles['Heading3']))
    if i == 1:
        story.append(Paragraph(
            "<b>씬 길이:</b> 2.5초<br/>"
            "<b>목표 메시지:</b> 고민하는 사람에게 답을 찾아줌<br/>"
            "<b>화면 구성:</b> 손을 스마트폰을 들고 떠오르는 여행지 생각 중인 표정, 따뜻한 창문 조명<br/>"
            "<b>내레이션:</b> '여행한컷, 오늘은 어디로 갈까?'<br/>"
            "<b>사용 도구:</b> Gemini (이미지 생성), ElevenLabs (내레이션)<br/>"
            "<b>사용 목적:</b> 브랜드 인지도 제공<br/>"
            "<b>입력 프롬프트 (Gemini):</b> 'A young Korean adult sitting at a cozy desk, looking thoughtfully at a smartphone...'<br/>"
            "<b>출력 파일:</b> scene1_start.png",
            styles['Normal']))
    elif i == 2:
        story.append(Paragraph(
            "<b>씬 길이:</b> 3초<br/>"
            "<b>목표 메시지:</b> 서비스 사용 방법 직관적 소개<br/>"
            "<b>화면 구성:</b> 스마트폰 화면의 여행지 카드 3장 UI<br/>"
            "<b>내레이션:</b> '세 개면 충분하니까'<br/>"
            "<b>사용 도구:</b> Gemini (이미지 생성), Dreamina (모션 생성)<br/>"
            "<b>입력 프롬프트 (Gemini):</b> 'Close-up of a modern smartphone displaying a fictional travel recommendation app...'<br/>"
            "<b>출력 파일:</b> scene2_app_interface.png, scene2_motion.mp4",
            styles['Normal']))
    elif i == 3:
        story.append(Paragraph(
            "<b>씬 길이:</b> 3.5초<br/>"
            "<b>목표 메시지:</b> 추천 결과 실감나게 전달<br/>"
            "<b>화면 구성:</b> 해변의 건조한 모래 위, 한 명의 여행객이 바다를 바라봄<br/>"
            "<b>내레이션:</b> '오늘은 특별한 하루,<br/>여행한컷이 골라줬어'<br/>"
            "<b>사용 도구:</b> Gemini (이미지 생성), Dreamina (모션 생성), ElevenLabs (내레이션)<br/>"
            "<b>입력 프롬프트 (Gemini):</b> 'A peaceful Korean seaside at golden hour, a lone traveler standing near the shore...'<br/>"
            "<b>출력 파일:</b> scene3_seaside.png, scene3_motion.mp4",
            styles['Normal']))
    elif i == 4:
        story.append(Paragraph(
            "<b>씬 길이:</b> 1초<br/>"
            "<b>목표 메시지:</b> 브랜드 마무리 및 행동 유도<br/>"
            "<b>화면 구성:</b> 로고와 함께 슬로건, CTA 버튼<br/>"
            "<b>내레이션:</b> '지금 바로 여행한컷에서 만나보세요'<br/>"
            "<b>사용 도구:</b> CapCut (영상 편집), ElevenLabs (내레이션)<br/>"
            "<b>출력 파일:</b> scene4_end_logo.png<br/>"
            "<b>프롬프트 수정:</b> '손은 화면의 5분의 1 이내' 추가로 인해 이미지 품질 개선",
            styles['Normal']))
    story.append(Spacer(1, 10))

# Tool usage summary
story.append(Paragraph("[사용 도구 요약]", styles['Heading2']))
story.append(Paragraph(
    "<b>텍스트 생성:</b> ElevenLabs (내레이션)<br/>"
    "<b>이미지 생성:</b> Gemini, Dreamina<br/>"
    "<b>영상 생성:</b> Dreamina (모션), CapCut (편집)<br/>"
    "<b>오디오 생성:</b> ElevenLabs (목소리)<br/>",
    styles['Normal']))
story.append(Spacer(1, 15))

# Work log
story.append(Paragraph("[작업 기록]", styles['Heading2']))
story.append(Paragraph(
    "2026-12-31 10:20: 씬 1 인트로 이미지 생성 (Gemini) - 기본 프롬프트로 성공<br/>"
    "2026-12-31 10:35: 씬 2 앱 UI 이미지 생성 - 3카드 디자인 완료<br/>"
    "2026-12-31 10:50: 씬 3 해변 이미지 생성 - golden hour 톤 적용<br/>"
    "2026-12-31 11:05: 씬 1-3 모션 영상 생성 (Dreamina) - 자연스러운 움직임 구현<br/>"
    "2026-12-31 11:20: 내레이션 생성 (ElevenLabs) - 속도 0.9배로 조정<br/>"
    "2026-12-31 11:35: 전체 영상 통합 (CapCut) - 9초 길이로 마무리<br/>"
    "2026-12-31 11:50: 최종 검수 및 파일명 정리 완료",
    styles['Normal']))
story.append(Spacer(1, 15))

# Final video info
story.append(Paragraph("[최종 영상 파일 정보]", styles['Heading2']))
story.append(Paragraph(
    "<b>파일명:</b> 여행한컷.mp4<br/>"
    "<b>길이:</b> 9초<br/>"
    "<b>해상도:</b> 1280x720<br/>"
    "<b>프레임레이트:</b> 30fps<br/>"
    "<b>파일 크기:</b> 4.2MB<br/>"
    "<b>포맷:</b> MP4 (H.264)",
    styles['Normal']))

doc.build(story)
print("PDF created:", os.path.abspath(pdf_path))