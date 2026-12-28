// Draw continuous, responsive connectors from the actual rendered node bounds.
// The source edge metadata remains the single source of truth for connections.
(() => {
  const ns='http://www.w3.org/2000/svg';
  let frame;
  const roundedPath=points=>{
    let d=`M ${points[0][0]} ${points[0][1]}`;
    for(let i=1;i<points.length-1;i++){
      const a=points[i-1],b=points[i],c=points[i+1];
      const ab=Math.hypot(b[0]-a[0],b[1]-a[1]),bc=Math.hypot(c[0]-b[0],c[1]-b[1]);
      const radius=Math.min(7,ab/2,bc/2);
      if(!radius||!ab||!bc){d+=` L ${b[0]} ${b[1]}`;continue;}
      const before=[b[0]-(b[0]-a[0])*radius/ab,b[1]-(b[1]-a[1])*radius/ab];
      const after=[b[0]+(c[0]-b[0])*radius/bc,b[1]+(c[1]-b[1])*radius/bc];
      d+=` L ${before[0]} ${before[1]} Q ${b[0]} ${b[1]} ${after[0]} ${after[1]}`;
    }
    const end=points.at(-1);return d+` L ${end[0]} ${end[1]}`;
  };
  function draw(figure){
    if(!figure.getClientRects().length)return;
    const body=figure.querySelector('.ai-visual-body'),bounds=body.getBoundingClientRect();
    let svg=body.querySelector(':scope > .ai-connectors');
    if(!svg){svg=document.createElementNS(ns,'svg');svg.classList.add('ai-connectors');svg.setAttribute('aria-hidden','true');body.prepend(svg);}
    svg.setAttribute('viewBox',`0 0 ${bounds.width} ${bounds.height}`);svg.setAttribute('width',bounds.width);svg.setAttribute('height',bounds.height);
    const markerId='arrow-'+figure.dataset.sourceKey;
    svg.innerHTML=`<defs><marker id="${markerId}" viewBox="0 0 8 8" refX="7.2" refY="4" markerWidth="7" markerHeight="7" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 1 L7 4 L1 7" fill="none" stroke="#8da5bf" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></marker></defs>`;
    const boxes=new Map([...body.querySelectorAll('[data-flow-node]')].map(node=>{
      const r=node.getBoundingClientRect();return[node.dataset.flowNode,{node,left:r.left-bounds.left,right:r.right-bounds.left,top:r.top-bounds.top,bottom:r.bottom-bounds.top,cx:r.left+r.width/2-bounds.left,cy:r.top+r.height/2-bounds.top}];
    }));
    const edges=[...body.querySelectorAll('[data-flow-edge]')].map(el=>{const[from,to]=el.dataset.flowEdge.split('->');return{from,to,el};});
    const direction=edges.map(e=>({e,a:boxes.get(e.from),b:boxes.get(e.to)}));
    for(const {e,a,b}of direction){
      if(!a||!b)continue;
      const fork=direction.filter(x=>x.e.from===e.from),merge=direction.filter(x=>x.e.to===e.to);
      const forkStacked=fork.length>1&&Math.max(...fork.map(x=>x.b.top))-Math.min(...fork.map(x=>x.b.top))>20;
      const mergeStacked=merge.length>1&&Math.max(...merge.map(x=>x.a.bottom))-Math.min(...merge.map(x=>x.a.bottom))>35;
      const horizontal=Math.abs(a.cy-b.cy)<Math.min(a.bottom-a.top,b.bottom-b.top)/2&&b.left>a.right;
      let points;
      if(horizontal){points=[[a.right,a.cy],[b.left,b.cy]];}
      else if(forkStacked){
        // Stacked branches share a side rail, preserving parallel alternatives on phones.
        const ancestor=a.node.closest('.ai-lane');
        const rail=ancestor?Math.max(8,ancestor.getBoundingClientRect().left-bounds.left+4):10;
        const exit=Math.min(...fork.map(x=>x.b.top),a.bottom+18)-8;
        const entry=b.top-14;
        points=[[a.cx,a.bottom],[a.cx,exit],[rail,exit],[rail,entry],[b.cx,entry],[b.cx,b.top]];
      }else if(mergeStacked){
        const rail=b.right+Math.min(12,bounds.width-b.right-6);
        points=[[a.right,a.cy],[rail,a.cy],[rail,b.top-16],[b.cx,b.top-16],[b.cx,b.top]];
      }else{
        const mid=fork.length>1?(a.bottom+Math.min(...fork.map(x=>x.b.top)))/2:merge.length>1?(Math.max(...merge.map(x=>x.a.bottom))+b.top)/2:(a.bottom+b.top)/2;
        points=[[a.cx,a.bottom],[a.cx,mid],[b.cx,mid],[b.cx,b.top]];
      }
      // Remove zero-length segments before rounding the corners.
      points=points.filter((p,i)=>!i||Math.abs(p[0]-points[i-1][0])+Math.abs(p[1]-points[i-1][1])>.1);
      const path=document.createElementNS(ns,'path');path.setAttribute('d',roundedPath(points));path.setAttribute('marker-end',`url(#${markerId})`);path.dataset.connectorEdge=e.from+'->'+e.to;svg.append(path);
    }
    figure.dataset.connectorsReady='true';
  }
  function redraw(){cancelAnimationFrame(frame);frame=requestAnimationFrame(()=>document.querySelectorAll('.ai-visual').forEach(draw));}
  const observer=new ResizeObserver(redraw);document.querySelectorAll('.ai-visual-body').forEach(el=>observer.observe(el));
  window.addEventListener('resize',redraw);window.addEventListener('hashchange',redraw);
  document.fonts?.ready.then(redraw);redraw();
})();
