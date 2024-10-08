import {
  TextField,
  Grid2 as Grid,
} from "@mui/material";

function FormFields({employee, setEmployee, fields}) {
  const handleChange = (e) => {
    const { name, value } = e.target;
    setEmployee({
      ...employee,
      [name]: value,
    });
  };

  return fields.map((field, i) => {
    return (
      <Grid
        item
        xs={12}
        key={"grid-"+i}
      >
        <TextField
          key={"text-"+i}
          fullWidth
          label={field.label}
          name={field.name}
          value={
            employee[field.name]
            
          }
          onChange={handleChange}
          required
          type={field.type}
          slotProps={{
            input: {
              style: {
                backgroundColor: "#f0f0f0", // Fundo cinza
              },
            },
          }}
        />
      </Grid>
    )
  })
}

export default FormFields