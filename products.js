// 제품 설명과 화면 경로를 한곳에서 관리합니다. 실제 UI는 이미지 경로만 교체할 수 있습니다.
window.interlinkProducts = {
  itp: {
    code: 'PCCS · 인터컴', title: '호출을 놓치지 않는\n운영의 중심.',
    description: '단말 상태를 확인하고, 통화·방송·비상벨을 처리하는 인터컴 관제 프로그램입니다.',
    features: ['단말별 상태와 수신 목록 확인', '개별 통화·그룹 통화·전체 방송', '비상벨 확인과 다른 서버 연계'],
    status: '실제 제품 UI', image: 'assets/itp-main.png',
    caption: 'ItpManager 실제 UI · 설명서 제작 환경의 예시 데이터',
    note: 'PCCS 중 인터컴 제품을 소개합니다. 도어락 제어 전체의 구현 완료를 의미하지 않습니다.'
  },
  avas: {
    code: 'AVAS', title: '영상 속 변화를\n확인할 수 있도록.',
    description: '분석 서버의 카메라와 경보를 확인하고, 분석 구역과 감지 시간표를 설정하는 영상 분석 관제 프로그램입니다.',
    features: ['서버·카메라와 경보 확인', '카메라별 분석 구역·선 설정', '경보 이력 조회와 감지 시간표 관리'],
    status: '실제 제품 UI', image: 'assets/avas-live.png',
    caption: 'AvasManager 실제 UI · AvasDemo 시연 영상',
    note: '분석 결과는 카메라 구성과 운용 환경에 따라 달라집니다.'
  },
  dmrs: {
    code: 'DMRS', title: '떨어진 현장도\n가까이에서 관리.',
    description: '현장 PC의 상태를 확인하고 원격 제어와 프로그램 관리를 수행하는 운영·유지보수 솔루션입니다.',
    features: ['현장 PC 연결·자원 상태 확인', '원격 화면 제어와 파일 전송', '프로그램 제어와 업데이트 배포'],
    status: '실제 제품 UI', image: 'assets/dmrs-main.png',
    caption: 'SysRemoteManager 실제 UI · 설명서 제작 환경의 예시 데이터',
    note: '관리 대상 PC의 연결 구성과 사용자 권한에 따라 사용 가능한 기능이 달라집니다.'
  },
  avms: {
    code: 'AVMS', title: '여러 시점의 영상을\n하나의 흐름으로.',
    description: '카메라의 라이브 영상을 모아 보고 녹화 영상과 이벤트를 조회하는 영상 관리 프로그램입니다.',
    features: ['라이브 다분할 보기와 화면 구성 저장', '녹화 영상 재생과 시간 이동', '이벤트 조회와 북마크 관리'],
    status: '실제 제품 UI', image: 'assets/avms-live.png',
    caption: 'AvmsMediaManager 실제 UI · AvasDemo 시연 영상',
    note: '현재 구현된 영상 관리 프로그램을 소개합니다. 월모니터 전용 제품은 별도 개발 범위입니다.'
  },
  cmcs: {
    code: 'CMCS', title: '현장의 위치와\n상황을 함께.',
    description: '센서·이벤트와 위치 정보를 연결하고, 도면과 조감도를 중심으로 현장을 파악하는 통합 관제 시스템을 개발하고 있습니다.',
    features: ['2D 도면과 3D 조감도', '건물·층별 공간 구성', '위치 탐색과 장비 배치'],
    status: '실제 개발 UI', image: 'assets/cmcs-map.png',
    caption: 'CmcsManager 1.9.0 실제 UI · 개발 환경의 도면 예시',
    note: '현재 개발 중인 도면·조감도 화면입니다. 센서·이벤트의 통합 연동은 개발 방향을 포함합니다.'
  }
};
