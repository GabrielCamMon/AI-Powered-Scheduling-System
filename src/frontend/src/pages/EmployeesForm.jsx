import { useState } from "react";
import {
  Box,
  Container,
  TextField,
  Button,
  Typography,
  Avatar,
  Grid2 as Grid,
} from "@mui/material";
import PersonIcon from "@mui/icons-material/Person"; // Ícone de usuário

const EmployeeForm = () => {
  const [employee, setEmployee] = useState({
    name: "",
    email: "",
    address: "",
    dob: "",
    emergencyContact: "",
  });

  const [photo, setPhoto] = useState(null); // Estado para armazenar a foto

  const handleChange = (e) => {
    const { name, value } = e.target;
    setEmployee({
      ...employee,
      [name]: value,
    });
  };

  const handlePhotoChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      setPhoto(URL.createObjectURL(file)); // Carregar a imagem selecionada
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    // Handle employee submission logic
    console.log("Employee added:", employee);
  };

  return (
    <Container maxWidth="sm">
      <Box sx={{ my: 4 }}>
        <Typography variant="h4" gutterBottom>
          Add Employee
        </Typography>
        <form onSubmit={handleSubmit}>
          <Grid container spacing={2} direction="column">
            <Grid container alignItems="center" spacing={2}>
              <Grid item>
                {/* Avatar clicável */}
                <label htmlFor="upload-photo">
                  <input
                    style={{ display: "none" }} // Ocultar o input
                    accept="image/*"
                    id="upload-photo"
                    type="file"
                    onChange={handlePhotoChange}
                  />
                  <Avatar
                    src={photo || null} // Exibe a foto se houver, senão o ícone de usuário
                    sx={{
                      width: 100,
                      height: 100,
                      borderRadius: "12px", // Bordas arredondadas para um formato quadrado
                      backgroundColor: "#f0f0f0", // Fundo cinza quando não há imagem
                      cursor: "pointer", // Mudar cursor para indicar clique
                    }}
                  >
                    {!photo && <PersonIcon sx={{ fontSize: 50 }} />}{" "}
                    {/* Ícone de usuário */}
                  </Avatar>
                </label>
              </Grid>
            </Grid>

            <Grid xs={12}>
              <TextField
                fullWidth
                label="Name"
                name="name"
                value={employee.name}
                onChange={handleChange}
                required
                slotProps={{
                  input: {
                    style: {
                      backgroundColor: "#f0f0f0", // Fundo cinza
                    },
                  },
                }}
              />
            </Grid>
            <Grid xs={12}>
              <TextField
                fullWidth
                label="Email"
                name="email"
                value={employee.email}
                onChange={handleChange}
                required
                slotProps={{
                  input: {
                    style: {
                      backgroundColor: "#f0f0f0", // Fundo cinza
                    },
                  },
                }}
              />
            </Grid>
            <Grid xs={12}>
              <TextField
                fullWidth
                label="Address"
                name="address"
                value={employee.address}
                onChange={handleChange}
                required
                slotProps={{
                  input: {
                    style: {
                      backgroundColor: "#f0f0f0", // Fundo cinza
                    },
                  },
                }}
              />
            </Grid>
            <Grid xs={12}>
              <TextField
                fullWidth
                label="Date of Birth"
                name="dob"
                type="date"
                value={employee.dob}
                onChange={handleChange}
                required
                slotProps={{
                  inputLabel: {
                    shrink: true,
                  },
                  input: {
                    style: {
                      backgroundColor: "#f0f0f0", // Fundo cinza
                    },
                  },
                }}
              />
            </Grid>
            <Grid xs={12}>
              <TextField
                fullWidth
                label="In case of emergency contact"
                name="emergencyContact"
                value={employee.emergencyContact}
                onChange={handleChange}
                required
                slotProps={{
                  input: {
                    style: {
                      backgroundColor: "#f0f0f0", // Fundo cinza
                    },
                  },
                }}
              />
            </Grid>
            <Grid container justifyContent="flex-end" xs={12}>
              <Button
                type="submit"
                variant="contained"
                color="primary"
                disableElevation
                sx={{
                  borderRadius: "12px",
                  textTransform: "none", // Aumentando o border-radius do botão
                }}
              >
                Add Employee
              </Button>
            </Grid>
          </Grid>
        </form>
      </Box>
    </Container>
  );
};

export default EmployeeForm;
