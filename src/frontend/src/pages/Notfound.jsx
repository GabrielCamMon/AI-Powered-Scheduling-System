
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
        {404}
      </Typography>
      <Typography variant="h4" gutterBottom>
        {language.page_not_found}
      </Typography>
      <Typography variant="body1">
        {language.given_url_not_found}
      </Typography>
      <Button
        variant="contained" 
        color="primary" 
        component={Link} 
        to="/" 
        sx={{ mt: 2 }}
      >
        {language.go_to_home}
      </Button>
    </Box>
  );
};

export default NotFound;
