import { useState } from "react";
import {
  Box,
  Container,
  Button,
  Typography,
  Avatar,
  Grid2 as Grid,
} from "@mui/material";
import PersonIcon from "@mui/icons-material/Person"; // Ícone de usuário
import FormFields from "../components/FormFields";

const EmployeeForm = ({language, setLanguage}) => {
  const [employee, setEmployee] = useState({
    name: "",
    email: "",
    address: "",
    dob: "",
    emergencyContact: "",
  });

  const [photo, setPhoto] = useState(null); // Estado para armazenar a foto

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

  const fields = [
    {
      name: "name",
      label: language.name,
      type: "text"
    },
    {
      name: "email",
      label: language.email,
      type: "text"
    },
    {
      name: "adress",
      label: language.address,
      type: "text"
    },
    {
      name: "dob",
      label: "",
      type: "date"
    },
    {
      name: "emergencyContact",
      label: language.emergency_contact,
      type: "text"
    }
  ]

  return (
    <Container maxWidth="sm">
      <Box sx={{ my: 4 }}>
        <Typography variant="h4" gutterBottom>
          {language.add_employee}
        </Typography>
        <form onSubmit={handleSubmit}>
          <Grid container spacing={2} direction="column">
            {/* Upload image */}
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
            {/* Fields */}
            <FormFields
              language={language}
              setLanguage={setLanguage}
              employee={employee}
              setEmployee={setEmployee}
              fields={fields}
            />
            {/* Button */}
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
                {language.add_employee}
              </Button>
            </Grid>

          </Grid>
        </form>
      </Box>
    </Container>
  );
};

export default EmployeeForm;
