---
titulo: "Forma: engine 3D headless em Rust para agentes (sem bpy de 953MB)"
autor: "@s21walker"
rede: X
data: 2026-12-02
area: agentes
url: https://x.com/s21walker/status/2128250689319244235
veredito: não verificado
tags: [post, rede/x, area/agentes, tema/mcp, veredito/nao-verificado, relevancia/media]
---
# Forma: engine 3D headless em Rust para agentes (sem bpy de 953MB)

**@s21walker** · 2026-12-02 · [post original](https://x.com/s21walker/status/2128250689319244235) · ❤ 1909 · 🔖 3306

## Resumo
Segundo o autor, o Forma, lançado em 12/2, é uma engine 3D headless em Rust puro de 1.2MB que substitui o bpy do Blender (953MB), com sintaxe de pipe e seletores semânticos para encurtar o código que agentes geram. Ele compara com o Blender 5.3: RAM máxima de 223MB para 2.16MB, tempo de 1,306.8ms para 16.9ms até exportar GLB e, em 67 testes, Pass@3 de 79.1% para 95.5% com redução média de 3.49x dos tokens de conclusão. Segundo ele, a ferramenta renderiza PNGs de estúdio em 4ms sem GPU, gera SVG com dimensões, não cobre rigging de personagem nem animação por keyframes e é MIT, acessível via npx -y forma-3d ou pelo servidor MCP forma-3d-mcp.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** média

## Texto original
> AI한테 블렌더로 3D 모델 하나 짜 달라고 할 때마다 왜 이렇게 무겁고 오류가 잦을까 싶으셨다면 이 도구가 답입니다
>
> 기존 블렌더(`bpy`)는 정점 번호를 일일이 찍는 구조라 AI가 코드를 짤 때 쉽게 깨지고 실행마다 953MB를 띄워야 했지만, 어제(12/2) 공개된 'Forma'는 헤드리스 3D 엔진을 순수 러스트(Rust) 1.2MB로 다시 짜서 이 병목을 통째로 없앴기 때문입니다
>
> 1) 숫자로 보는 체감 차이 (블렌더 5.3 대비)
> - 용량과 램: 설치 크기 953MB → 1.2MB (약 800배 축소), 최대 램 223MB → 2.16MB (103배 절감)
> - 실행 속도: 콜드 스타트부터 GLB 내보내기까지 1,306.8ms → 16.9ms (77배 빠름)
> - AI 작업 효율: 67건 비교 테스트 기준 Pass@3 통과율 79.1% → 95.5%, 컴플리션 토큰 평균 3.49배(최대 15.5배) 절감
>
> 2) 왜 AI가 훨씬 잘 다루나요
> - `box | bevel | shell | cut` 같은 파이프 문법과 `top_rim`, `vertical` 같은 의미 기반 선택자를 써서 코드 길이가 중앙값 기준 5.6배(644 → 115토큰) 짧아졌습니다
> - GPU 없이도 4면(정면·우측·상단·등각) 스튜디오 PNG를 4ms 만에 렌더해 AI가 자기 결과물을 눈으로 검증하기 좋고, 치수 포함 SVG 설계도까지 뽑아 줍니다
>
> 3) 내 작업에 어디까지 쓸 수 있나요
> - 캐릭터 리깅이나 키프레임 애니메이션까지 대체하진 못하지만, 소품·기구물·하우징을 코드로 찍거나 기존 `.glb`를 불러와 경량화(`decimate`)한 뒤 Three.js용 `.glb`로 넘길 때 특히 강합니다
> - Rust 빌드 없이도 `npx -y forma-3d`나 MCP 서버(`npx -y forma-3d-mcp`)로 클로드 코드 등에 바로 붙여 써볼 수 있습니다 (MIT 오픈소스)
>
> GitHub 저장소
> https://github.com/wrong-nebula/forma

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
