import {describe,it,expect,beforeAll} from 'vitest';
import request from 'supertest';

let app:any;
beforeAll(async()=>{
  process.env.DEMO_MODE='true';
  app=(await import('./index')).default;
});

describe('AgentSphere API',()=>{
  it('exposes health endpoint and a bounded DB status',async()=>{
    const r=await request(app).get('/health');
    expect([200,503]).toContain(r.status);
  });
  it('rejects invalid registration payloads',async()=>{
    const r=await request(app).post('/api/auth/register').send({email:'bad'});
    expect(r.status).toBe(400);
  });
  it('requires non-empty execution input',async()=>{
    const r=await request(app).post('/api/execute').send({input:''});
    expect(r.status).toBe(400);
  });
  it('publishes an OpenAPI document',async()=>{
    const r=await request(app).get('/api/openapi.json');
    expect(r.status).toBe(200);
    expect(r.body.openapi).toBe('3.0.3');
    expect(r.body.paths['/api/workflows']).toBeDefined();
  });
  it('serves API documentation entry page',async()=>{
    const r=await request(app).get('/api/docs');
    expect(r.status).toBe(200);
    expect(r.text).toContain('AgentSphere API');
  });
});
