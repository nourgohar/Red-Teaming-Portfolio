import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { lessons, dayPlans, modules, packetData } from '../web/src/content/course.ts';
import { validImport } from '../web/src/lib/store.ts';
assert.equal(lessons.length, 14, '14 canonical sprint lessons');
assert.equal(new Set(lessons.map(x => x.id)).size, 14, 'lesson IDs are unique');
assert.deepEqual(lessons.map(x => x.day), Array.from({length:14}, (_,i)=>i+1));
assert.equal(dayPlans.length, 90, 'journey has 90 assignments');
assert.deepEqual(dayPlans.map(x=>x.day),Array.from({length:90},(_,i)=>i+1));
assert.deepEqual(dayPlans.slice(0,14).map(x=>x.lessonId),lessons.map(x=>x.id),'sprint and journey share canonical lesson IDs');
const manifest=JSON.parse(readFileSync(new URL('../content/manifest.json',import.meta.url),'utf8'));
assert.deepEqual(manifest.tracks.interviewSprint.lessonIds,lessons.map(x=>x.id),'manifest uses canonical sprint IDs');
assert.equal(manifest.tracks['90DayJourney'].days,90);
for(const lesson of lessons){
  for(const field of ['objectives','theory','demo','practical','challenge','hints','observations','troubleshooting','assessment','interview','evidence','references','packet']) assert.ok(lesson[field],`${lesson.id} has ${field}`);
  assert.equal(lesson.hints.length,3,`${lesson.id} has three hint levels`);
  assert.ok(modules.some(m=>lesson.module.includes(m.id)),`${lesson.id} maps to a module`);
  for(const r of lesson.references) assert.match(r.url,/^https:\/\//);
}
assert.ok(Object.keys(packetData).length >= 10, 'synthetic datasets are available');
const validState={completed:[],labStatus:{},hints:{},notes:{},evidence:[],scores:{},daily:{},settings:{dailyMinutes:180,displayName:''}};
assert.equal(validImport({schemaVersion:1,state:validState}),true,'valid progress import accepted');
assert.equal(validImport({schemaVersion:2,state:validState}),false,'unknown import version rejected');
assert.equal(validImport({schemaVersion:1,state:{...validState,completed:'bad'}}),false,'malformed progress rejected');
console.log('Course validation passed: 14 canonical lessons, 90 continuous days, complete required lesson fields, valid module and source references.');
