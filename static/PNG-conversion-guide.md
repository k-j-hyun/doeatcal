# PNG 변환 가이드

현재 아이콘은 SVG 형식으로 제공됩니다. 일부 브라우저나 플랫폼에서는 PNG 형식이 더 호환성이 좋을 수 있습니다.

## SVG를 PNG로 변환하는 방법

### 1. 온라인 변환 도구 사용
- [CloudConvert](https://cloudconvert.com/svg-to-png)
- [Convertio](https://convertio.co/svg-png/)
- [Online-Convert](https://image.online-convert.com/convert-to-png)

### 2. 로컬 도구 사용

#### Inkscape (무료)
```bash
# 설치 후 명령어 사용
inkscape icon-192.svg --export-png=icon-192.png --export-width=192 --export-height=192
inkscape icon-512.svg --export-png=icon-512.png --export-width=512 --export-height=512
```

#### ImageMagick (무료)
```bash
# 설치 후 명령어 사용
convert icon-192.svg -resize 192x192 icon-192.png
convert icon-512.svg -resize 512x512 icon-512.png
```

### 3. 브라우저에서 변환
1. SVG 파일을 브라우저에서 열기
2. 개발자 도구(F12) 열기
3. 콘솔에서 다음 코드 실행:

```javascript
// SVG를 PNG로 변환하는 코드
function svgToPng(svgElement, width, height) {
  const canvas = document.createElement('canvas');
  const ctx = canvas.getContext('2d');
  const data = new XMLSerializer().serializeToString(svgElement);
  const DOMURL = window.URL || window.webkitURL || window;
  
  const img = new Image();
  const svgBlob = new Blob([data], {type: 'image/svg+xml;charset=utf-8'});
  const url = DOMURL.createObjectURL(svgBlob);
  
  img.onload = function() {
    canvas.width = width;
    canvas.height = height;
    ctx.drawImage(img, 0, 0, width, height);
    DOMURL.revokeObjectURL(url);
    
    const pngUrl = canvas.toDataURL('image/png');
    const downloadLink = document.createElement('a');
    downloadLink.href = pngUrl;
    downloadLink.download = `icon-${width}x${height}.png`;
    downloadLink.click();
  };
  
  img.src = url;
}

// 192x192 PNG 생성
svgToPng(document.querySelector('svg'), 192, 192);

// 512x512 PNG 생성
svgToPng(document.querySelector('svg'), 512, 512);
```

## PNG 파일로 교체하는 방법

1. PNG 파일 생성 후 `static` 폴더에 저장
2. 파일명을 `icon-192.png`, `icon-512.png`로 변경
3. `main.py`의 매니페스트 부분 수정:
   ```python
   "src": "/static/icon-192.png",  # .svg -> .png
   "type": "image/png",            # svg+xml -> png
   ```
4. `sw.js`에서도 확장자 변경
5. HTML의 apple-touch-icon도 .png로 변경

## 현재 상태
- ✅ SVG 아이콘 파일 생성됨
- ✅ 매니페스트에서 SVG 참조 설정됨
- ⚠️ PNG 파일은 필요시 위 방법으로 생성