
import { Box, Typography, Button } from '@mui/material';
import { Link } from 'react-router-dom';

const NotFound = ({language, setLanguage, nr}) => {
  return (
    <Box 
      sx={{ 
        display: 'flex', 
        flexDirection: 'column', 
        alignItems: 'center', 
        justifyContent: 'center', 
        height: '100vh', 
        textAlign: 'center' 
      }}
    >
      <Typography variant="h1" component="div" gutterBottom>
        {nr}
      </Typography>
      <Typography variant="h4" gutterBottom>
        Página não encontrada
      </Typography>
      <Typography variant="body1">
        A página que você está procurando não existe ou foi movida.
      </Typography>
      <Button 
        variant="contained" 
        color="primary" 
        component={Link} 
        to="/" 
        sx={{ mt: 2 }}
      >
        Voltar para Home
      </Button>
    </Box>
  );
};

export default NotFound;
