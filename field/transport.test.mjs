import test from 'node:test';
import assert from 'node:assert/strict';
import {captureTransport} from './transport.js';
test('uses protected endpoint',async()=>{const t=captureTransport('secret',async(url,opts)=>{assert.equal(url,'/v1/demo/captures');assert.equal(opts.headers.Authorization,'Bearer secret');return {ok:true,json:async()=>({status:'created'})}});assert.equal((await t({id:'demo'})).status,'created')});
test('refusal is not acknowledgement',async()=>{await assert.rejects(captureTransport('secret',async()=>({ok:false,status:401}))({id:'demo'}))});
