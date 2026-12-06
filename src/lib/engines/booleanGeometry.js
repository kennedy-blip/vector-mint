import polygonClipping from 'polygon-clipping';
export function signedArea(points) { let a=0; for(let i=0;i<points.length;i++){const p=points[i],q=points[(i+1)%points.length];a+=p.x*q.y-q.x*p.y;} return a/2; }
const ring = points => [...points.map(p=>[p.x,p.y]),[points[0].x,points[0].y]];
const multi = points => [[ring(points)]];
export function booleanOperation(a,b,op='union') { if(a.length<3||b.length<3) throw new Error('Two closed outlines are required'); const x=multi(a),y=multi(b); const result=op==='subtract'?polygonClipping.difference(x,y):op==='intersect'?polygonClipping.intersection(x,y):op==='xor'?polygonClipping.xor(x,y):polygonClipping.union(x,y); return result.map(poly=>poly.map(r=>r.slice(0,-1).map(([x,y])=>({x,y})))); }
export const BOOLEAN_ENGINE_NOTE='Boolean operations work on flattened polygon outlines, not native Bézier curves.';