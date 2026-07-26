import React from 'react';

export interface Column<T> {
  header: string;
  accessorKey: keyof T | ((row: T) => React.ReactNode);
}

export interface TableProps<T> {
  data: T[];
  columns: Column<T>[];
}

export function Table<T>({ data, columns }: TableProps<T>) {
  return (
    <div className="w-full overflow-x-auto border rounded-lg">
      <table className="w-full text-left text-sm">
        <thead className="bg-muted text-muted-foreground uppercase text-xs">
          <tr>
            {columns.map((col, idx) => (
              <th key={idx} className="px-4 py-3 font-semibold">
                {col.header}
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y">
          {data.map((row, rowIdx) => (
            <tr key={rowIdx} className="hover:bg-muted/50">
              {columns.map((col, colIdx) => (
                <td key={colIdx} className="px-4 py-3">
                  {typeof col.accessorKey === 'function'
                    ? col.accessorKey(row)
                    : (row[col.accessorKey] as React.ReactNode)}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
