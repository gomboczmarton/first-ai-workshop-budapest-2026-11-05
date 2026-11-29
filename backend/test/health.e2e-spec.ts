import { Test } from '@nestjs/testing';
import { INestApplication } from '@nestjs/common';
import request from 'supertest';
import { App } from 'supertest/types.js';
import { PostgreSqlContainer, StartedPostgreSqlContainer } from '@testcontainers/postgresql';

// Integration test against a real PostgreSQL: Testcontainers starts one in Docker.
// TEST_DATABASE_URL points it at an existing PostgreSQL instead (for example in CI).
describe('GET /api/health (e2e)', () => {
  let container: StartedPostgreSqlContainer | undefined;
  let app: INestApplication<App>;

  beforeAll(async () => {
    if (!process.env.TEST_DATABASE_URL) {
      container = await new PostgreSqlContainer('postgres:17').start();
    }
    process.env.DATABASE_URL = process.env.TEST_DATABASE_URL ?? container!.getConnectionUri();
    const { AppModule } = await import('../src/app.module.js');
    const moduleRef = await Test.createTestingModule({ imports: [AppModule] }).compile();
    app = moduleRef.createNestApplication();
    app.setGlobalPrefix('api');
    await app.init();
  }, 120_000);

  afterAll(async () => {
    await app?.close();
    await container?.stop();
  });

  it('is up, with the database', () => {
    return request(app.getHttpServer())
      .get('/api/health')
      .expect(200)
      .expect((res) => expect(res.body.info.database.status).toBe('up'));
  });
});
