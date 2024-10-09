import {
  TableCell,
  Chip,
} from "@mui/material";

function ScheduleRow({employee}) {
  return (
    <>
      {employee.shifts.map((shift, i) => (
        <TableCell key={i} sx={{ padding: 0, margin: 0 }}>
          <Chip
            label={
              <>
                <div>{shift.type}</div>
                <div style={{ color: "gray" }}>{shift.time}</div>
              </>
            }
            sx={{
              height: "auto",
              width: "120px",
              fontSize: "16px",
              backgroundColor: `${shift.color}`,
              border: `2px solid ${shift.color}`,
              borderRadius: "8px",
              paddingY: 0.5,
              margin: 0
            }}
          />
        </TableCell>
      ))}
    </>
  )
}

export default ScheduleRow