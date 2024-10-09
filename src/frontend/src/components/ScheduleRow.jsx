import React from 'react';
import { TableCell, Chip } from "@mui/material";

function ScheduleRow({ employee }) {
  const generateShiftTime = (shiftType) => {
    switch (shiftType) {
      case "Shift 1":
        return "07:00 - 15:00";
      case "Shift 2":
        return "15:00 - 22:00";
      case "Shift 3":
        return "22:00 - 07:00";
      default:
        return <div style={{ paddingTop: "6px", paddingBottom: "10px" }}>  </div>; // For unavailable shifts
    }
  };

  return (
    <>
      {employee.shifts.map((shift, i) => (
        <TableCell key={i} sx={{ padding: 0, margin: 0 }}>
          <Chip
            label={
              <>
                <div>{shift.type}</div>
                <div style={{ color: "gray", fontSize: "12px" }}>{generateShiftTime(shift.type)}</div>
              </>
            }
            sx={{
              height: "auto",
              width: "120px",
              "& .MuiChip-label": {
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                padding: "4px 0",
              },
              backgroundColor: shift.color,
              border: `2px solid ${shift.color}`,
              borderRadius: "8px",
              margin: 0
            }}
          />
        </TableCell>
      ))}
    </>
  );
}

export default ScheduleRow;