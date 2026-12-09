import test from 'node:test';
import assert from 'node:assert/strict';
import {syncCapture} from './sync.js';
const capture={id:'demo-1',lon:-12,lat:10,synthetic:true,status:'local'};
test('acknowledged only',async()=>{assert.equal((await syncCapture(capture,async()=>({id:'demo-1',status:'created'}))).status,'synced');assert.equal(capture.status,'local')});
test('network failure retains local state',async()=>{await assert.rejects(syncCapture(capture,async()=>{throw Error('offline')}));assert.equal(capture.status,'local')});
test('wrong acknowledgment rejected',async()=>{await assert.rejects(syncCapture(capture,async()=>({id:'other',status:'created'})))});
test('invalid coordinates rejected',async()=>{await assert.rejects(syncCapture({...capture,lon:181},async()=>({})))});
