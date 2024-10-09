import {
  TableCell,
  Chip,
} from "@mui/material";

function ScheduleRow({ employee }) {
  const generateRandomTime = () => {
    const startHour = Math.floor(Math.random() * (15 - 7 + 1)) + 7;
    const endHour = Math.floor(Math.random() * (22 - startHour + 1)) + startHour;
    return `${startHour.toString().padStart(2, '0')}:00 - ${endHour.toString().padStart(2, '0')}:00`;
  };

  return (
    <>
      {employee.shifts.map((shift, i) => (
        <TableCell key={i} sx={{ padding: 0, margin: 0 }}>
          <Chip
            label={
              <>
                <div>{shift.type}</div>
                <div style={{ color: "gray" }}>{generateRandomTime()}</div>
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