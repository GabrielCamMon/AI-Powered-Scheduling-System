import {
  Avatar,
  Grid2 as Grid,
} from "@mui/material";
import PersonIcon from "@mui/icons-material/Person"; // Ícone de usuário


function FormImage({photo, setPhoto}) {
  const handlePhotoChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      setPhoto(URL.createObjectURL(file)); // Carregar a imagem selecionada
    }
  };

  return (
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
  )
}

export default FormImage