# 🚀 CANoe MF4 Data Analyzer

> Lightweight Python-based visualization tool for `.mf4` logging data from CANoe environments

---

## 📌 Overview
**CANoe MF4 Data Analyzer**는 자동차 엔지니어링 환경에서 생성되는 `.mf4` 로깅 파일을 빠르고 직관적으로 시각화하기 위한 Python 기반 도구입니다.  
복잡한 상용 분석 툴 없이도 핵심 신호를 즉각적으로 확인하여 분석 효율을 높여줍니다.

---

## ✨ Features
- 📊 **CANoe Logging 분석**  
  `.mf4` 파일 내 시계열 데이터 시각화

- 🔋 **BMS / Power 분석**  
  SOC, 전압, 전류 등 주요 전력 지표 빠른 확인

- 🔁 **상태 분석 (Step Graph)**  
  릴레이 및 시스템 모드 변화 시각화

- 🎯 **Interactive Cursor**  
  `mplcursors` 기반 Timestamp / Value 확인 및 다중 마커 지원

---

## 🖼️ Preview
> (여기에 스크린샷 추가하면 GitHub에서 훨씬 잘 먹힙니다)

---

## ⚙️ Installation

```bash
pip install asammdf matplotlib mplcursors
```

---

## 🔧 Configuration (Signal Mapping)

실제 CAN 신호명은 코드 상단의 `SIGNAL_CONFIG`에서 관리됩니다.  
사용 환경(CANDB)에 맞게 신호명을 수정하세요.

```python
SIGNAL_CONFIG = {
    "Title1": {
        "SigTitle1": "CANDB Signal Name1", # 신호 설명1
        "SigTitle2": "CANDB Signal Name2", # 신호 설명2
        "SigTitle3": "CANDB Signal Name3"  # 신호 설명3
    },
    "Title2": {
        "SigTitle1": "CANDB Signal Name1", # 신호 설명4
        "SigTitle2": "CANDB Signal Name2"  # 신호 설명5
    }
}
```

---

## 🚀 Usage
1. `main.py` 실행
2. GUI에서 **🚀 Load File & Analyze** 클릭
3. `.mf4` 파일 선택
4. 자동 그래프 생성 및 분석

---

## 📂 Project Structure
```bash
.
├── main.py
├── analyzer/
├── config/
└── README.md
```

---

## 🛣️ Roadmap
- [ ] MDF Channel Explorer: `mdf.channels_db` 기능을 활용하여 GUI 내에서 전체 신호를 검색하고 선택하는 기능 추가
- [ ] Layout Save/Load: 자주 사용하는 신호 조합을 설정 파일(JSON)로 저장하고 불러오는 기능
- [ ] Dark Mode UI: 가독성을 높이기 위한 시각적 테마 개선

---

## 📄 License
This project is licensed under the MIT License.

---

## 👤 Author
- jsshin2301-dot  
- https://github.com/jsshin2301-dot

---
