import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Avatar,
} from "@mui/material";
import ScheduleRow from "./ScheduleRow";
import { Person as PersonIcon } from "@mui/icons-material";

function ScheduleComponent({schedule, language, weeknumber}) {
  return (
    <TableContainer
      component={Paper}
      sx={{
        mt: 3
      }}
    >
      <Table>
        <TableHead>
          <TableRow>
            {
              [language.week+" "+weeknumber].
              concat(language.weekdays).map((col, i) => {
                return (
                  <TableCell
                    key={i}
                  >
                    {col}
                  </TableCell>
                )
              })
            }
          </TableRow>
        </TableHead>
        <TableBody>
          {schedule.map((employee, index) => (
            <>
              <TableRow sx={{ borderBottom: "1px solid #ddd" }}>
                <TableCell
                  sx={{
                    display: "flex",
                    alignItems: "center",
                    borderBottom: "none",
                    paddingRight: 0,
                  }}
                >
                  <Avatar
                    alt={employee.name}
                    src={employee.image || undefined}
                    sx={{ width: 40, height: 40, mr: 1, borderRadius: 0 }}
                  >
                    <PersonIcon />
                  </Avatar>
                  {employee.name}
                </TableCell>
                <ScheduleRow
                  key={index}
                  employee={employee}
                />
              </TableRow>
            </>
          ))}
        </TableBody>
      </Table>
    </TableContainer>
  )
}

export default ScheduleComponent