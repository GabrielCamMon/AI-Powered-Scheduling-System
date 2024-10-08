import {
  Button,
  Grid2 as Grid,
} from "@mui/material";

function AddButton({text}) {
  return (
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
        {text}
      </Button>
    </Grid>
  )
}

export default AddButton