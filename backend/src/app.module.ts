import { Module } from '@nestjs/common';
import { TypeOrmModule } from '@nestjs/typeorm';
import { join } from 'node:path';
import { HealthModule } from './health/health.module.js';

// Local default; tests and other environments set DATABASE_URL.
const databaseUrl =
  process.env.DATABASE_URL ?? 'postgres://carsharing:carsharing@localhost:5432/carsharing';

@Module({
  imports: [
    TypeOrmModule.forRoot({
      type: 'postgres',
      url: databaseUrl,
      autoLoadEntities: true,
      synchronize: false, // the schema changes only through migrations
      migrations: [join(import.meta.dirname, 'migrations', '*.{js,ts}')],
      migrationsRun: true,
    }),
    HealthModule,
  ],
})
export class AppModule {}
