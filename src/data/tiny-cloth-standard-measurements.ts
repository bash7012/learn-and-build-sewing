import chart from './tiny-cloth-standard-measurements.json';

export type MeasurementColumn =
  | 'height'
  | 'chest'
  | 'waist'
  | 'hip'
  | 'backLength'
  | 'shoulder'
  | 'arm'
  | 'insideLeg'
  | 'neck';
export type SizeRow = (typeof chart.baby)[number] | (typeof chart.children)[number];
export type FullerFigureRow = (typeof chart.fullerFigure)[number];
export type Unit = 'cm' | 'in';
type MeasurementSet = Record<MeasurementColumn, number>;

export const tinyClothStandardMeasurements = chart;

export const measurementColumns = chart.columns as MeasurementColumn[];

export const sizeRows: SizeRow[] = [...chart.baby, ...chart.children];

export const columnLabels: Record<MeasurementColumn, string> = {
  height: 'Height',
  chest: 'Chest',
  waist: 'Waist',
  hip: 'Hip',
  backLength: 'Back length',
  shoulder: 'Shoulder',
  arm: 'Arm',
  insideLeg: 'Inside leg',
  neck: 'Neck',
};

export function formatMeasurement(value: number): string {
  return String(value);
}

export function measurementValue(
  row: SizeRow,
  unit: Unit,
  column: MeasurementColumn,
): number {
  return (row[unit] as MeasurementSet)[column];
}
