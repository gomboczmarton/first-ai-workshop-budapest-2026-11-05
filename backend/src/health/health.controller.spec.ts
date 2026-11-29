import { Test } from '@nestjs/testing';
import { HealthCheckService, TypeOrmHealthIndicator } from '@nestjs/terminus';
import { HealthController } from './health.controller.js';

describe('HealthController', () => {
  it('reports the database check', async () => {
    const health = { check: vi.fn(async (checks: Array<() => unknown>) => ({ status: 'ok', info: await checks[0]() })) };
    const database = { pingCheck: vi.fn(async () => ({ database: { status: 'up' } })) };
    const moduleRef = await Test.createTestingModule({
      controllers: [HealthController],
      providers: [
        { provide: HealthCheckService, useValue: health },
        { provide: TypeOrmHealthIndicator, useValue: database },
      ],
    }).compile();

    const result = await moduleRef.get(HealthController).check();

    expect(database.pingCheck).toHaveBeenCalledWith('database');
    expect(result).toEqual({ status: 'ok', info: { database: { status: 'up' } } });
  });
});
