import {
  Select,
  MenuItem,
  FormControl,
} from "@mui/material";

function Dropdown(ml, state, setState, alias, values) {
  return (
    <FormControl sx={{ ml: ml }}>
      <Select
        value={
          state ? state : ""
        }
        onChange={(e) => setState(e.target.value)}
        displayEmpty
        sx={{
          backgroundColor: "transparent",
          border: "none",
          "& .MuiOutlinedInput-notchedOutline": { border: 0 },
          "&:hover .MuiOutlinedInput-notchedOutline": { border: 0 },
        }}
        inputProps={{ "aria-label": alias }}
      >
        <MenuItem value="">
          <em>{alias}</em>
        </MenuItem>
        {
          values.map((value, i) => {
            return (
              <MenuItem
                key={i}
                value={value}
              >
                {value}
              </MenuItem>
            )
          })
        }
      </Select>
    </FormControl>
  )
}

export default Dropdown