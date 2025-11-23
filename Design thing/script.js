// script.js

// ===== Canvas setup =====
let spiralReady = false;
const canvas = document.getElementById('turtleCanvas');
const ctx    = canvas.getContext('2d');
const W      = 700,
      H      = 700,
      dpr    = window.devicePixelRatio || 1;

canvas.width        = W * dpr;
canvas.height       = H * dpr;
canvas.style.width  = `${W}px`;
canvas.style.height = `${H}px`;
ctx.scale(dpr, dpr);
ctx.lineWidth = 2;
ctx.lineJoin  = 'round';
ctx.lineCap   = 'round';
ctx.imageSmoothingEnabled = false;

// Spiral variables
let a = 0,
    b = 0,
    angle = 0;
let x = W / 2,
    y = H / 2;
const spiralPoints     = [];
let isDarkMode         = false;
let spiralColor        = '#000';
let hasAnimatedRedraw  = false;
let calendarHasFlipped = false;

// Initial stroke is white so it’s visible on black
ctx.strokeStyle = 'white';

// ===== Dark Mode Toggle =====
function toggleMode() {
  isDarkMode = !isDarkMode;
  document.body.classList.toggle('darkmode', isDarkMode);
  spiralColor = isDarkMode ? '#FFF' : '#000';
  smoothColorTransition();
}
function smoothColorTransition() {
  ctx.clearRect(0, 0, W, H);
  ctx.strokeStyle = spiralColor;
  ctx.beginPath();
  spiralPoints.forEach(seg => {
    ctx.moveTo(seg.from.x, seg.from.y);
    ctx.lineTo(seg.to.x, seg.to.y);
  });
  ctx.stroke();
}
function easeInOut(t) {
  return t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
}

// ===== Main spiral draw =====
function draw() {
  if (b >= 196) {
    document.getElementById('canvas-container').classList.add('shrink');
    setTimeout(() => document.getElementById('branding').classList.add('show'), 2000);
    setTimeout(() => {
      ['top', 'right', 'bottom', 'left'].forEach(side => {
        document.querySelector(`.line.${side}`)
                .style.animation = `draw${side[0].toUpperCase() + side.slice(1)} 0.5s forwards`;
      });
    }, 4000);
    setTimeout(() => {
      document.getElementById('logo-group').classList.add('move-to-corner');
      document.getElementById('canvas-container').classList.add('nudge-corner');
    }, 5750);
    setTimeout(() => {
      document.body.classList.add('scrolled');
      document.body.classList.remove('no-scroll');
      enableScrollEffect();
      setTimeout(() => document.body.classList.add('blacked'), 3000);
      document.getElementById('white-overlay').addEventListener('animationend', () => {
        if (!hasAnimatedRedraw) {
          spiralColor = isDarkMode ? '#FFF' : '#000';
          redrawSpiralInColor(spiralColor, () => {
            hasAnimatedRedraw = true;
            initDarkLightToggle();

            document.body.classList.add('show-toggle');
            spiralReady = true;
          });
        }
      });
    }, 6750);
    return;
  }

  ctx.beginPath();
  ctx.moveTo(x, y);
  angle += b * Math.PI / 180;
  const nx = x + a * Math.cos(angle);
  const ny = y + a * Math.sin(angle);
  ctx.lineTo(nx, ny);
  ctx.stroke();
  spiralPoints.push({ from: { x, y }, to: { x: nx, y: ny } });
  x = nx;
  y = ny;
  a += 1.8;
  b += 0.8;
  requestAnimationFrame(draw);
}

// ===== Redraw spiral =====
function redrawSpiralInColor(color, onFinish) {
  ctx.clearRect(0, 0, W, H);
  ctx.strokeStyle = color;
  let i = 0;
  function step() {
    if (i >= spiralPoints.length) {
      if (onFinish) onFinish();
      return;
    }
    const s = spiralPoints[i++];
    ctx.beginPath();
    ctx.moveTo(s.from.x, s.from.y);
    ctx.lineTo(s.to.x, s.to.y);
    ctx.stroke();
    requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}

// ===== Scroll-based effects + Calendar Flip + Phrase Animations =====
function enableScrollEffect() {
  const logo       = document.getElementById('logo-group');
  const whiteO     = document.getElementById('white-overlay');
  const blackS     = document.getElementById('black-slice');
  const canvasE    = document.getElementById('turtleCanvas');
  const newPage    = document.getElementById('new-page');

  const calendar   = document.getElementById('calendar-flip');
  const pages      = calendar.querySelectorAll('.calendar-container .card');
  const finalCal   = calendar.querySelector('.calendar-final');
  const hobbies    = document.getElementById('hobbies-section');

  // Phrase-by-phrase elements
  const startPhrase  = document.getElementById('start-phrase');
  const givenWord    = document.querySelector('.given');
  const thisWord     = document.querySelector('.this-word');
  const middlePhrase = document.getElementById('middle-phrase');
  const wordI        = document.querySelector('.i');
  const wordCan      = document.querySelector('.can');
  const wordTell     = document.querySelector('.tell');
  const wordYou      = document.querySelector('.you');
  const endPhrase    = document.getElementById('end-phrase');

  function updateSpiral() {
    const y = window.scrollY;

    // 1) Logo movement, white/black slices, canvas inversion
    logo.style.transform   = `translateY(${y}px) scale(0.23)`;
    whiteO.style.transform = `translateY(${100 - 100 * (y / window.innerHeight)}%)`;
    const bh = Math.min(15 + (y / window.innerHeight) * 75, 100);
    blackS.style.height    = `${bh}vh`;
    const sliceTop = window.innerHeight - blackS.getBoundingClientRect().height;
    if (logo.getBoundingClientRect().bottom <= sliceTop) {
      canvasE.classList.remove('inverted');
      canvasE.style.zIndex = '2';
    } else {
      canvasE.classList.add('inverted');
      canvasE.style.zIndex = '999';
    }

    // 2) Background-color transitions only if new-page is not visible
    if (!newPage.classList.contains('slide-in')) {
      const t1 = window.innerHeight * 0.1,
            t2 = window.innerHeight * 0.4,
            t3 = window.innerHeight * 0.6,
            t4 = window.innerHeight * 0.9;

      if (y < t1) {
        document.body.style.backgroundColor = 'black';
        whiteO.style.opacity = '1';
      } else if (y < t2) {
        const e = easeInOut((y - t1) / (t2 - t1));
        document.body.style.backgroundColor = `rgb(${Math.round(255 * e)},${Math.round(255 * e)},0)`;
        whiteO.style.opacity = '1';
      } else if (y < t3) {
        document.body.style.backgroundColor = 'rgb(255,255,0)';
        whiteO.style.opacity = '0';
      } else if (y < t4) {
        const e = easeInOut((y - t3) / (t4 - t3));
        document.body.style.backgroundColor = `rgb(255,${Math.round(255 * (1 - e))},${Math.round(255 * e)})`;
        whiteO.style.opacity = '0';
      } else {
        document.body.style.backgroundColor = 'white';
        whiteO.style.opacity = '0';
      }
    }

    // 3) Calendar flip & fade logic
    const visibleStart = window.innerHeight * 0.9,
          visibleEnd   = window.innerHeight * 1.7;
    if (y >= visibleStart && y <= visibleEnd) {
      if (!calendar.classList.contains('show')) {
        if (!calendarHasFlipped) {
          calendar.classList.add('show');
          pages.forEach((p, i) => {
            p.style.animation      = `flipPage 0.6s ease forwards`;
            p.style.animationDelay = `${i * 0.15}s`;
          });
          setTimeout(() => finalCal.classList.add('show'), pages.length * 150 + 600);
          calendarHasFlipped = true;
        } else {
          calendar.classList.add('show');
          finalCal.classList.add('show');
        }
      }
    } else {
      calendar.classList.remove('show');
      finalCal.classList.remove('show');
    }

    // 4) Invert calendar/hobbies on white background
    const t4b = window.innerHeight * 0.9;
    if (y >= t4b) {
      calendar.classList.add('inverted');
      hobbies.classList.add('inverted');
    } else {
      calendar.classList.remove('inverted');
      hobbies.classList.remove('inverted');
    }

    // 5) Show/hide hobbies
    const hobbyStart = visibleEnd;
    const hobbyEnd   = visibleEnd + (visibleEnd - visibleStart) * 1.5;
    if (y >= hobbyStart && y <= hobbyEnd) {
      hobbies.classList.add('show');
    } else {
      hobbies.classList.remove('show');
    }

    // 6) Phrase-by-phrase logic
    const base = hobbyEnd;
    if (y >= base +   0) { givenWord.classList.add('show'); } else { givenWord.classList.remove('show'); }
    if (y >= base + 200) { thisWord.classList.add('show'); } else { thisWord.classList.remove('show'); }
    if (y >= base + 600) { startPhrase.classList.add('move-up'); } else { startPhrase.classList.remove('move-up'); }

    if (y >= base +  900) { wordI.classList.add('show'); } else { wordI.classList.remove('show'); }
    if (y >= base + 1100) { wordCan.classList.add('show'); } else { wordCan.classList.remove('show'); }
    if (y >= base + 1300) { wordTell.classList.add('show'); } else { wordTell.classList.remove('show'); }
    if (y >= base + 1500) { wordYou.classList.add('show'); } else { wordYou.classList.remove('show'); }
    if (y >= base + 1800) { middlePhrase.classList.add('fade-out'); } else { middlePhrase.classList.remove('fade-out'); }
    if (y >= base + 2000) { endPhrase.classList.add('show-end'); } else { endPhrase.classList.remove('show-end'); }

    // 7) Fade in “Want to learn more” button
    const learnMoreBtn = document.getElementById('learn-more-btn');
    if (y >= base + 2200) {
      learnMoreBtn.classList.add('show');
    } else {
      learnMoreBtn.classList.remove('show');
    }
  }

  window.addEventListener('scroll', updateSpiral);
  (function loop() {
    updateSpiral();
    requestAnimationFrame(loop);
  })();
}

// ===== Slide in the new page when the button is clicked =====
const newPage      = document.getElementById('new-page');
const learnMoreBtn = document.getElementById('learn-more-btn');

learnMoreBtn.addEventListener('click', () => {
  document.body.classList.add('no-scroll');
  newPage.classList.add('slide-in');
  window.scrollTo(0, 0);
  requestAnimationFrame(() => {
    newPage.scrollTop = 0;
  });
});

// ===== Scroll INSIDE #new-page (Panel 1) =====
const itemName        = document.getElementById('item-name');
const itemAge         = document.getElementById('item-age');
const itemNationality = document.getElementById('item-nationality');
const itemLocation    = document.getElementById('item-location');
const itemGender      = document.getElementById('item-gender');
const newPage2        = document.getElementById('new-page-2');

newPage.addEventListener('scroll', () => {
  const scrollY      = newPage.scrollTop;
  const fullHeight   = newPage.scrollHeight;
  const viewHeight   = newPage.clientHeight;

  const triggerNamePos        = 0.10 * fullHeight;
  const triggerAgePos         = 0.25 * fullHeight;
  const triggerNationalityPos = 0.40 * fullHeight;
  const triggerLocationPos    = 0.55 * fullHeight;
  const triggerGenderPos      = 0.75 * fullHeight;

  itemName      .classList.toggle('show-name',        scrollY >= triggerNamePos);
  itemAge       .classList.toggle('show-age',         scrollY >= triggerAgePos);
  itemNationality.classList.toggle('show-nationality',scrollY >= triggerNationalityPos);
  itemLocation  .classList.toggle('show-location',    scrollY >= triggerLocationPos);
  itemGender    .classList.toggle('show-gender',      scrollY >= triggerGenderPos);

  if (scrollY + viewHeight >= fullHeight - 10) {
    document.getElementById('new-page-2').classList.add('slide-in-2');
  }
});

// ===== Scroll INSIDE #new-page-2 (Panel 2) =====
const plContainer   = document.getElementById('pl-container');
const plItems       = Array.from(document.querySelectorAll('.pl-item'));
const projContainer = document.getElementById('proj-container');
const projItems     = Array.from(document.querySelectorAll('.proj-item'));
const csTitle2      = document.getElementById('cs-title');
const newPage2Ref   = document.getElementById('new-page-2');

function updateCSSection() {
  const scrollY      = newPage2Ref.scrollTop;
  const Htotal       = newPage2Ref.scrollHeight - newPage2Ref.clientHeight;

  const plFadeIn     = 0.08 * Htotal;
  const plFullyIn    = 0.30 * Htotal;
  const projFadeIn   = 0.45 * Htotal;
  const projFullyIn  = 0.60 * Htotal;
  const projFadeOut  = 0.85 * Htotal;
  const csReturnEnd  = 0.98 * Htotal;

  if (scrollY < plFadeIn) {
    const pct   = scrollY / plFadeIn;
    const curY  = window.innerHeight/2 + (20 - window.innerHeight/2) * pct;
    const curFS = 4 + (1.5 - 4) * pct;
    csTitle2.style.opacity   = '1';
    csTitle2.style.top       = `${curY}px`;
    csTitle2.style.left      = `${window.innerWidth/2}px`;
    csTitle2.style.transform = 'translateX(-50%)';
    csTitle2.style.fontSize  = `${curFS}rem`;
  } else if (scrollY < projFadeIn) {
    csTitle2.style.opacity   = '1';
    csTitle2.style.top       = '20px';
    csTitle2.style.left      = `${window.innerWidth/2}px`;
    csTitle2.style.transform = 'translateX(-50%)';
    csTitle2.style.fontSize  = '1.5rem';
  } else if (scrollY < projFadeOut) {
    csTitle2.style.opacity = '0';
  } else if (scrollY < csReturnEnd) {
    const pct2   = (scrollY - projFadeOut) / (csReturnEnd - projFadeOut);
    const curFS2 = 1.5 + (4 - 1.5) * pct2;
    const curY2  = 20 + (window.innerHeight/2 - 20) * pct2;
    csTitle2.style.opacity   = `${pct2}`;
    csTitle2.style.top       = `${curY2}px`;
    csTitle2.style.left      = `${window.innerWidth/2}px`;
    csTitle2.style.transform = 'translateX(-50%)';
    csTitle2.style.fontSize  = `${curFS2}rem`;
  } else {
    csTitle2.style.opacity   = '1';
    csTitle2.style.top       = `${window.innerHeight/2}px`;
    csTitle2.style.left      = `${window.innerWidth/2}px`;
    csTitle2.style.transform = 'translate(-50%,-50%)';
    csTitle2.style.fontSize  = '4rem';
  }

  if (scrollY >= plFadeIn && scrollY < projFadeIn) {
    plContainer.classList.add('show');
    projContainer.classList.remove('show');
    plItems.forEach((item,i) => {
      const angleRad = 2*Math.PI*i/plItems.length - Math.PI/2;
      const xOff     = 160 * Math.cos(angleRad);
      const yOff     = 160 * Math.sin(angleRad);
      const start    = plFadeIn + (i+1)/(plItems.length+1)*(plFullyIn-plFadeIn);
      if (scrollY >= start) {
        item.classList.add('show-item');
        item.style.transform = `translate(calc(-50% + ${xOff}px), calc(-50% + ${yOff}px)) scale(1)`;
      } else {
        item.classList.remove('show-item');
        item.style.transform = 'translate(-50%,-50%) scale(0)';
      }
    });
  } else {
    plContainer.classList.remove('show');
    plItems.forEach(item => {
      item.classList.remove('show-item');
      item.style.transform = 'translate(-50%,-50%) scale(0)';
    });
  }

  if (scrollY >= projFadeIn && scrollY < projFadeOut) {
    projContainer.classList.add('show');
    plContainer.classList.remove('show');
    projItems.forEach((item,i) => {
      const angleRad = 2*Math.PI*i/projItems.length - Math.PI/2;
      const xOff     = 80 * Math.cos(angleRad);
      const yOff     = 80 * Math.sin(angleRad);
      const start    = projFadeIn + (i+1)/(projItems.length+1)*(projFullyIn-projFadeIn);
      if (scrollY >= start) {
        item.classList.add('show-item');
        item.style.transform = `translate(calc(-50% + ${xOff}px), calc(-50% + ${yOff}px)) scale(1)`;
      } else {
        item.classList.remove('show-item');
        item.style.transform = 'translate(-50%,-50%) scale(0)';
      }
    });
  } else {
    projContainer.classList.remove('show');
    projItems.forEach(item => {
      item.classList.remove('show-item');
      item.style.transform = 'translate(-50%,-50%) scale(0)';
    });
  }

  if (scrollY + newPage2Ref.clientHeight >= newPage2Ref.scrollHeight - 10) {
    document.getElementById('new-page-3').classList.add('slide-in-3');
  }
}
newPage2Ref.addEventListener('scroll', updateCSSection);

const observer2 = new MutationObserver(() => {
  if (newPage2Ref.classList.contains('slide-in-2')) {
    csTitle2.style.opacity   = '1';
    csTitle2.style.top       = '20px';
    csTitle2.style.left      = `${window.innerWidth/2}px`;
    csTitle2.style.transform = 'translateX(-50%)';
    csTitle2.style.fontSize  = '4rem';
    plContainer.classList.remove('show');
    projContainer.classList.remove('show');
    updateCSSection();
    observer2.disconnect();
  }
});
observer2.observe(newPage2Ref, { attributes: true, attributeFilter: ['class'] });

// ===== Panel 3 (“Mathematics”) Scroll Logic =====
const newPage3Ref           = document.getElementById('new-page-3');
const mathTitle             = document.getElementById('math-title');
const topicsContainer       = document.getElementById('topics-container');
const achievementsContainer = document.getElementById('achievements-container');

function updateMathSection() {
  const scrollY  = newPage3Ref.scrollTop;
  const Htotal   = newPage3Ref.scrollHeight - newPage3Ref.clientHeight;

  const topicsFadeIn    = 0.08 * Htotal;
  const topicsFullyIn   = 0.45 * Htotal;
  const achievesFadeIn  = 0.60 * Htotal;
  const achievesFullyIn = 0.85 * Htotal;
  const mathReturnEnd   = 0.98 * Htotal;

  if (scrollY < topicsFadeIn) {
    const pct   = scrollY / topicsFadeIn;
    const curY  = window.innerHeight/2 + (20 - window.innerHeight/2) * pct;
    const curFS = 4 + (1.5 - 4) * pct;
    mathTitle.style.opacity   = '1';
    mathTitle.style.top       = `${curY}px`;
    mathTitle.style.left      = `${window.innerWidth/2}px`;
    mathTitle.style.transform = 'translateX(-50%)';
    mathTitle.style.fontSize  = `${curFS}rem`;
  } else if (scrollY < achievesFadeIn) {
    mathTitle.style.opacity   = '1';
    mathTitle.style.top       = '20px';
    mathTitle.style.left      = `${window.innerWidth/2}px`;
    mathTitle.style.transform = 'translateX(-50%)';
    mathTitle.style.fontSize  = '1.5rem';
  } else if (scrollY < mathReturnEnd) {
    mathTitle.style.opacity = '0';
  } else {
    mathTitle.style.opacity   = '1';
    mathTitle.style.top       = `${window.innerHeight/2}px`;
    mathTitle.style.left      = `${window.innerWidth/2}px`;
    mathTitle.style.transform = 'translate(-50%,-50%)';
    mathTitle.style.fontSize  = '4rem';
  }

  topicsContainer      .classList.toggle('show-topics',      scrollY >= topicsFadeIn && scrollY < topicsFullyIn);
  achievementsContainer.classList.toggle('show-achievements',scrollY >= achievesFadeIn && scrollY < achievesFullyIn);
}

newPage3Ref.addEventListener('scroll', () => {
  updateMathSection();
  const scrollY = newPage3Ref.scrollTop;
  const fullH   = newPage3Ref.scrollHeight;
  const viewH   = newPage3Ref.clientHeight;
  if (scrollY + viewH >= fullH - 10) {
    document.getElementById('new-page-4').classList.add('slide-in-4');
  }
});

const observer3 = new MutationObserver(() => {
  if (newPage3Ref.classList.contains('slide-in-3')) {
    mathTitle.style.opacity   = '1';
    mathTitle.style.top       = '20px';
    mathTitle.style.left      = `${window.innerWidth/2}px`;
    mathTitle.style.transform = 'translateX(-50%)';
    mathTitle.style.fontSize  = '4rem';
    topicsContainer.classList.remove('show-topics');
    achievementsContainer.classList.remove('show-achievements');
    updateMathSection();
    observer3.disconnect();
  }
});
observer3.observe(newPage3Ref, { attributes: true, attributeFilter: ['class'] });

// ===== Panel 4 (“Chemistry”) Scroll Logic =====
const newPage4Ref    = document.getElementById('new-page-4');
const chemTitle      = document.getElementById('chem-title');
const chemTopicsCont = document.getElementById('chem-topics-container');
const chemTopicItems = Array.from(document.querySelectorAll('#chem-topics-grid .concept-item'));
const chemMoreCont   = document.getElementById('chem-achievements-container');
const chemMoreItems  = Array.from(document.querySelectorAll('#chem-achievements-grid .concept-item'));

function updateChemSection() {
  const scrollY = newPage4Ref.scrollTop;
  const Htotal  = newPage4Ref.scrollHeight - newPage4Ref.clientHeight;

  const fadeIn1   = 0.08 * Htotal;
  const fullyIn1  = 0.45 * Htotal;
  const fadeIn2   = 0.60 * Htotal;
  const fullyIn2  = 0.85 * Htotal;
  const returnEnd = 0.98 * Htotal;

  if (scrollY < fadeIn1) {
    const pct   = scrollY / fadeIn1;
    const curY  = window.innerHeight/2 + (20 - window.innerHeight/2) * pct;
    const curFS = 4 + (1.5 - 4) * pct;
    chemTitle.style.opacity   = '1';
    chemTitle.style.top       = `${curY}px`;
    chemTitle.style.fontSize  = `${curFS}rem`;
    chemTitle.style.transform = 'translateX(-50%)';
  } else if (scrollY < fadeIn2) {
    chemTitle.style.opacity   = '1';
    chemTitle.style.top       = '20px';
    chemTitle.style.fontSize  = '1.5rem';
    chemTitle.style.transform = 'translateX(-50%)';
  } else if (scrollY < returnEnd) {
    chemTitle.style.opacity = '0';
  } else {
    chemTitle.style.opacity   = '1';  
    chemTitle.style.top       = `${window.innerHeight/2}px`;
    chemTitle.style.fontSize  = '4rem';
    chemTitle.style.transform = 'translate(-50%,-50%)';
  }

  if (scrollY >= fadeIn1 && scrollY < fullyIn1) {
    chemTopicsCont.classList.add('show-concepts');
    chemMoreCont .classList.remove('show-more');
    chemTopicItems.forEach((item,i) => {
      const start = fadeIn1 + (i+1)/(chemTopicItems.length+1)*(fullyIn1-fadeIn1);
      item.classList.toggle('show-item', scrollY >= start);
    });
  } else {
    chemTopicsCont.classList.remove('show-concepts');
    chemTopicItems.forEach(i => i.classList.remove('show-item'));
  }

  if (scrollY >= fadeIn2 && scrollY < fullyIn2) {
    chemMoreCont .classList.add('show-more');
    chemTopicsCont.classList.remove('show-concepts');
    chemMoreItems.forEach((item,i) => {
      const start = fadeIn2 + (i+1)/(chemMoreItems.length+1)*(fullyIn2-fadeIn2);
      item.classList.toggle('show-item', scrollY >= start);
    });
  } else {
    chemMoreCont.classList.remove('show-more');
    chemMoreItems.forEach(i => i.classList.remove('show-item'));
  }
}

newPage4Ref.addEventListener('scroll', updateChemSection);

// ===== 1) Trigger Page 5 Slide-In when reaching the bottom of Page 4 =====
const newPage5Ref = document.getElementById('new-page-5');
newPage4Ref.addEventListener('scroll', () => {
  const scrollY    = newPage4Ref.scrollTop;
  const fullHeight = newPage4Ref.scrollHeight;
  const viewHeight = newPage4Ref.clientHeight;
  if (scrollY + viewHeight >= fullHeight - 10) {
    newPage5Ref.classList.add('slide-in-5');
  }
});

// observer for Chemistry -> Page 5 init
const obs4 = new MutationObserver(() => {
  if (newPage4Ref.classList.contains('slide-in-4')) {
    chemTitle.style.opacity   = '1';
    chemTitle.style.top       = '20px';
    chemTitle.style.fontSize  = '4rem';
    chemTitle.style.transform = 'translateX(-50%)';
    chemTopicsCont.classList.remove('show-concepts');
    chemMoreCont .classList.remove('show-more');
    updateChemSection();
    obs4.disconnect();
  }
});
obs4.observe(newPage4Ref, { attributes: true, attributeFilter: ['class'] });

// ===== Panel 5 (“Physics”) Scroll Logic =====
const physTitle        = document.getElementById('phys-title');
const physTopicsCont   = document.getElementById('phys-topics-container');
const physTopicItems   = Array.from(document.querySelectorAll('#phys-topics-grid .concept-item'));
const physMoreCont     = document.getElementById('phys-achievements-container');
const physMoreItems    = Array.from(document.querySelectorAll('#phys-achievements-grid .concept-item'));

function updatePhysSection() {
  const scrollY = newPage5Ref.scrollTop;
  const Htotal  = newPage5Ref.scrollHeight - newPage5Ref.clientHeight;

  const fadeIn1   = 0.08 * Htotal;
  const fullyIn1  = 0.45 * Htotal;
  const fadeIn2   = 0.60 * Htotal;
  const fullyIn2  = 0.85 * Htotal;
  const returnEnd = 0.98 * Htotal;

  if (scrollY < fadeIn1) {
    const pct = scrollY / fadeIn1;
    const curY = window.innerHeight / 2 + (20 - window.innerHeight / 2) * pct;
    const curFS = 4 + (1.5 - 4) * pct;
    physTitle.style.opacity = '1';
    physTitle.style.top = `${curY}px`;
    physTitle.style.fontSize = `${curFS}rem`;
  } else if (scrollY < fadeIn2) {
    physTitle.style.opacity = '1';
    physTitle.style.top = '20px';
    physTitle.style.fontSize = '1.5rem';
  } else if (scrollY < returnEnd) {
    physTitle.style.opacity = '0';
  } else {
    physTitle.style.opacity = '1';
    physTitle.style.top = `${window.innerHeight / 2}px`;
    physTitle.style.fontSize = '4rem';
    physTitle.style.transform = 'translate(-50%,-50%)';
  }

  if (scrollY >= fadeIn1 && scrollY < fullyIn1) {
    physTopicsCont.classList.add('show-concepts');
    physMoreCont.classList.remove('show-more');
    physTopicItems.forEach((item, i) => {
      if (scrollY >= fadeIn1 + (i + 1) / (physTopicItems.length + 1) * (fullyIn1 - fadeIn1)) {
        item.classList.add('show-item');
      } else {
        item.classList.remove('show-item');
      }
    });
  } else {
    physTopicsCont.classList.remove('show-concepts');
    physTopicItems.forEach(i => i.classList.remove('show-item'));
  }

  if (scrollY >= fadeIn2 && scrollY < fullyIn2) {
    physMoreCont.classList.add('show-more');
    physTopicsCont.classList.remove('show-concepts');
    physMoreItems.forEach((item, i) => {
      if (scrollY >= fadeIn2 + (i + 1) / (physMoreItems.length + 1) * (fullyIn2 - fadeIn2)) {
        item.classList.add('show-item');
      } else {
        item.classList.remove('show-item');
      }
    });
  } else {
    physMoreCont.classList.remove('show-more');
    physMoreItems.forEach(i => i.classList.remove('show-item'));
  }
}

newPage5Ref.addEventListener('scroll', updatePhysSection);

const obs5 = new MutationObserver(() => {
  if (newPage5Ref.classList.contains('slide-in-5')) {
    physTitle.style.opacity = '1';
    physTitle.style.top = '20px';
    physTitle.style.fontSize = '4rem';
    physTopicsCont.classList.remove('show-concepts');
    physMoreCont.classList.remove('show-more');
    updatePhysSection();
    obs5.disconnect();
  }
});
obs5.observe(newPage5Ref, { attributes: true, attributeFilter: ['class'] });


// ======== NEW-Page-6 ===============
// ===== Panel 6 (“Sports & Activities”) Scroll Logic (Reversible) =====
const newPage6Ref = document.getElementById('new-page-6');
const sportsTitle = document.getElementById('sports-title');
const sportsTopicsC = document.getElementById('sports-topics-container');
const sportsItems = Array.from(document.querySelectorAll('#sports-topics-grid .concept-item'));

const sportsMoreC = document.getElementById('sports-more-container');
const sportsMoreItems = Array.from(document.querySelectorAll('#sports-more-grid .concept-item'));

newPage5Ref.addEventListener('scroll', () => {
  const { scrollTop, scrollHeight, clientHeight } = newPage5Ref;
  if (scrollTop + clientHeight >= scrollHeight - 10) {
    newPage6Ref.classList.add('slide-in-6');
  }
});

function updateSportsSection() {
  const scrollY = newPage6Ref.scrollTop;
  const Htotal  = newPage6Ref.scrollHeight - newPage6Ref.clientHeight;
  if (Htotal <= 0) return;

  // Thresholds:
  const fadeIn1   = 0.08 * Htotal;  // start moving/shrinking title & bubble pop-in
  const fullyIn1  = 0.45 * Htotal;  // all 7 sport bubbles visible
  const fadeIn2   = 0.60 * Htotal;  // begin “Other Activities” fade-in
  const fullyIn2  = 0.85 * Htotal;  // all 6 activities visible
  const returnEnd = 0.98 * Htotal;  // re-center title if scrolled to very bottom

  // ─── Title (“Sports I Play”) ───
  if (scrollY < fadeIn1) {
    // Interpolate title from center → top, size 4rem → 1.5rem
    const pct   = scrollY / fadeIn1;
    const curY  = window.innerHeight / 2 + (20 - window.innerHeight / 2) * pct;
    const curFS = 4 + (1.5 - 4) * pct;
    sportsTitle.style.opacity   = '1';
    sportsTitle.style.top       = `${curY}px`;
    sportsTitle.style.fontSize  = `${curFS}rem`;
    sportsTitle.style.transform = 'translateX(-50%)';
  }
  else if (scrollY < fadeIn2) {
    // Pin at top (20px), size 1.5rem
    sportsTitle.style.opacity   = '1';
    sportsTitle.style.top       = '20px';
    sportsTitle.style.fontSize  = '1.5rem';
    sportsTitle.style.transform = 'translateX(-50%)';
  }
  else if (scrollY < returnEnd) {
    // Fade out from fadeIn2 → returnEnd
    sportsTitle.style.opacity = '0';
  }
  else {
    // Re-center at very bottom
    sportsTitle.style.opacity   = '1';
    sportsTitle.style.top       = `${window.innerHeight / 2}px`;
    sportsTitle.style.fontSize  = '4rem';
    sportsTitle.style.transform = 'translate(-50%, -50%)';
  }

  // ─── Sports Grid (7 bubbles) ───
  if (scrollY >= fadeIn1 && scrollY < fadeIn2) {
    // Show sports grid
    sportsTopicsC.classList.add('show-concepts');
    sportsTopicsC.classList.remove('fade-out');
    sportsTopicsC.style.opacity = '1';
  } else {
    // Hide sports grid before fadeIn1 or after fadeIn2
    sportsTopicsC.classList.remove('show-concepts');
    if (scrollY < fadeIn1) {
      sportsTopicsC.classList.remove('fade-out');
      sportsTopicsC.style.opacity = '0';
    }
  }

  // Toggle each of the 7 sport bubbles:
  sportsItems.forEach((item, i) => {
    const start_i = fadeIn1 + ((i + 1) / (sportsItems.length + 1)) * (fullyIn1 - fadeIn1);
    if (scrollY >= start_i && scrollY < fadeIn2) {
      item.classList.add('show-item');
      item.style.opacity   = '1';
      item.style.transform = 'translateY(0)';
    } else {
      item.classList.remove('show-item');
      item.style.opacity   = '0';
      item.style.transform = 'translateY(20px)';
    }
  });

  // Fade out sports grid if scrollY >= fullyIn1
  if (scrollY >= fullyIn1) {
    sportsTopicsC.classList.add('fade-out');
  } else {
    sportsTopicsC.classList.remove('fade-out');
  }

  // ─── “Other Activities” Grid (6 items) ───

  // 1) If scrollY is below fadeIn2, hide entire “Other Activities” container
  if (scrollY < fadeIn2) {
    sportsMoreC.classList.remove('show-more', 'fade-out');
    sportsMoreC.style.opacity = '0';
    sportsMoreItems.forEach(item => {
      item.classList.remove('show-item');
      item.style.opacity   = '0';
      item.style.transform = 'translateY(20px)';
    });
  }
  // 2) If scrollY between fadeIn2 and fullyIn2, show “Other Activities” and pop in items
  else if (scrollY >= fadeIn2 && scrollY < fullyIn2) {
    sportsMoreC.classList.add('show-more');
    sportsMoreC.classList.remove('fade-out');
    sportsMoreC.style.opacity = '1';

    sportsMoreItems.forEach((item, i) => {
      const start_j = fadeIn2 + ((i + 1) / (sportsMoreItems.length + 1)) * (fullyIn2 - fadeIn2);
      if (scrollY >= start_j) {
        item.classList.add('show-item');
        item.style.opacity   = '1';
        item.style.transform = 'translateY(0)';
      } else {
        item.classList.remove('show-item');
        item.style.opacity   = '0';
        item.style.transform = 'translateY(20px)';
      }
    });
  }
  // 3) If scrollY ≥ fullyIn2, fade out the entire “Other Activities” container
  else if (scrollY >= fullyIn2) {
    sportsMoreC.classList.add('fade-out');
  }
}

// Attach scroll listener to Panel 6
newPage6Ref.addEventListener('scroll', updateSportsSection);

// Initialize once Panel 6 slides in
new MutationObserver((obs) => {
  if (newPage6Ref.classList.contains('slide-in-6')) {
    sportsTitle.style.opacity   = '1';
    sportsTitle.style.top       = `${window.innerHeight / 2}px`;
    sportsTitle.style.fontSize  = '4rem';
    sportsTitle.style.transform = 'translateX(-50%)';
    updateSportsSection();
    obs.disconnect();
  }
}).observe(newPage6Ref, { attributes: true, attributeFilter: ['class'] });

// Attach the scroll listener to Panel 6
newPage6Ref.addEventListener('scroll', updateSportsSection);

// Initialize once Panel 6 actually slides in
new MutationObserver((obs) => {
  if (newPage6Ref.classList.contains('slide-in-6')) {
    // Force the title to start at center on first reveal
    sportsTitle.style.opacity   = '1';
    sportsTitle.style.top       = `${window.innerHeight / 2}px`;
    sportsTitle.style.fontSize  = '4rem';
    sportsTitle.style.transform = 'translateX(-50%)';
    updateSportsSection();
    obs.disconnect();
  }
}).observe(newPage6Ref, { attributes: true, attributeFilter: ['class'] });


// ===== Panel 7 (“Typing into the future”) =====

// ===== Panel 7 (“Typing into the future”) =====
const newPage7Ref = document.getElementById('new-page-7');
const typedTextEl = document.getElementById('typed-text');
const finalBtn    = document.getElementById('final-btn');
const futureTitle = document.getElementById('future-title');

// The full paragraph to type (including spaces/punctuation)
const fullText = 
  "Moving forward one of the main things I want to improve on is how I balance my school work with my ambitions. " +
  "This is a problem that has plagued me from way back. Whenever I focus on 1 " +
  "the other gets traded off, meaning I cannot balance the 2. Furthermore " +
  "specifically speaking I want to improve my Chinese, relative to all my other grades, " +
  "Chinese for me is the most challenging; not to mention the most boring. I have to find " +
  "a way to specify times within the week that I can allocate to these specific subjects. " +
  "I have to find a way to plan my week so that I can do both my school work and my work. " +
  "I also need to focus on following timelines; throughout my academic year "+
  "I have found it hard to follow a plan; not because I don't want to; but simply because I can't. "+
  "Sometimes I'm too fast, sometimes I'm too slow. Whatever work I do is done at my own pace, " +
  "and I can see that it creates problems not just for teachers but for me. As I am forced to complete tasks in a frenzy " +
  "and sometimes am too late for feedback. These are the issues that I see right now and want to work towards improving. ";


let hasStartedTyping = false;

// 1) When Page 6 scroll ends, slide-in Page 7
newPage6Ref.addEventListener('scroll', () => {
  const { scrollTop, scrollHeight, clientHeight } = newPage6Ref;
  if (scrollTop + clientHeight >= scrollHeight - 10 && !newPage7Ref.classList.contains('slide-in-7')) {
    newPage7Ref.classList.add('slide-in-7');
    futureTitle.style.opacity = '1';
  }
});

// 2) Once Page 7 is in view, begin typing exactly once
new MutationObserver((obs) => {
  if (newPage7Ref.classList.contains('slide-in-7') && !hasStartedTyping) {
    hasStartedTyping = true;
    typeFullText(fullText, typedTextEl, 10, () => {
      // When typing finishes, reveal the button
      finalBtn.classList.add('show');
    });
    obs.disconnect();
  }
}).observe(newPage7Ref, { attributes: true, attributeFilter: ['class'] });

/**
 * Types out `text` into `element` one character at a time, at `delay` ms per char.
 * Calls `onComplete()` once finished.
 */
function typeFullText(text, element, delay, onComplete) {
  let idx = 0;
  (function typeChar() {
    if (idx < text.length) {
      element.textContent += text[idx++];
      setTimeout(typeChar, delay);
    } else {
      if (onComplete) onComplete();
    }
  })();
}

// 3) Optionally, you can attach a click handler to `#final-btn`
//    to do whatever “Next” should do (e.g. hide Page 7 or slide in Page 8).
finalBtn.addEventListener('click', () => {
  // Example: simply log for now.
  console.log("Final button clicked. You can navigate away or reset here.");
});


// ===== New page 8 =====

// Slide in panel 8 when “final-btn” clicked
const newPage8 = document.getElementById('new-page-8');

document.getElementById('final-btn').addEventListener('click', () => {
  document.body.classList.add('no-scroll');
  document.getElementById('new-page-8').classList.add('slide-in');
});





// ───────── Click‑to‑Home on Spiral ─────────
const canvasContainer = document.getElementById('canvas-container');
const overlay = document.getElementById('fade-overlay');


function goHome() {
  if (!spiralReady) return;            // ignore clicks until ready

  // 1) fade OUT over 0.6s
  overlay.classList.add('active');

  // 2) after fade completes, reload the entire page to clear ALL state
  setTimeout(() => {
    location.reload();
  }, 600);
}


// Hook the spiral click up again (in case you need to re‑bind)
canvasContainer.style.cursor = 'pointer';
canvasContainer.addEventListener('click', goHome);


// Hook it up
canvasContainer.style.cursor = 'pointer';
canvasContainer.addEventListener('click', goHome);


// Hook it up:
canvasContainer.style.cursor = 'pointer';
canvasContainer.addEventListener('click', goHome);



// 3) hook the click on the spiral container
canvasContainer.style.cursor = 'pointer';
canvasContainer.addEventListener('click', goHome);


// Make the spiral clickable
canvasContainer.style.cursor = 'pointer';
canvasContainer.addEventListener('click', goHome);



// ===== Dark/Light Toggle init =====
function initDarkLightToggle() {
  const btn     = document.querySelector('.btn');
  const icon    = document.querySelector('.btn__icon');
  const canvasE = document.getElementById('turtleCanvas');
  let   isDark  = localStorage.getItem('darkmode') === 'true';

  function applyToggle() {
    document.body.classList.toggle('darkmode', isDark);
    canvasE.classList.toggle('inverted', isDark);
    icon.classList.toggle('fa-moon', isDark);
    icon.classList.toggle('fa-sun', !isDark);
    spiralColor = isDark ? '#FFF' : '#000';
    smoothColorTransition();
  }

  applyToggle();
  btn.addEventListener('click', () => {
    isDark = !isDark;
    localStorage.setItem('darkmode', isDark);
    icon.classList.add('animated');
    applyToggle();
    setTimeout(() => icon.classList.remove('animated'), 500);
  });
}

// ===== Typing with Mistakes =====
function typeWithMistakes(text, elementId, speed, mistakes) {
  const actions = [];
  for (let i = 0; i < text.length; i++) {
    const m = mistakes.find(m => m.index === i);
    if (m) {
      actions.push({ type: 'char',  char: m.wrong });
      actions.push({ type: 'pause', duration: speed * 3 });
      actions.push({ type: 'delete', count: 1 });
      actions.push({ type: 'pause', duration: speed });
    }
    actions.push({ type: 'char', char: text[i] });
  }
  let idx = 0;
  const el = document.getElementById(elementId);
  (function nextAction() {
    if (idx >= actions.length) return;
    const act = actions[idx++];
    if (act.type === 'char') {
      el.textContent += act.char;
      setTimeout(nextAction, speed);
    } else if (act.type === 'delete') {
      el.textContent = el.textContent.slice(0, -act.count);
      setTimeout(nextAction, speed);
    } else {
      setTimeout(nextAction, act.duration);
    }
  })();
}

// ===== Kick off Spiral & Typing =====
draw();
document.getElementById('black-slice')
  .addEventListener('animationend', () => {
    typeWithMistakes(
      'Who am I ?',
      'typewriter',
      240,
      [
        { index: 2, wrong: 'e' },
        { index: 4, wrong: 's' }
      ]
    );
  });
