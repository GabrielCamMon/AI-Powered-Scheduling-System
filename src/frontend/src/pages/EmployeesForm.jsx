import { useState } from "react";
import {
  Box,
  Container,
  Grid2 as Grid,
} from "@mui/material";
import TopicComponent from "../components/TopicComponent";
import FormImage from "../components/FormImage";
import FormFields from "../components/FormFields";
import AddButton from "../components/AddButton";

const EmployeeForm = ({language, setLanguage}) => {
  const [employee, setEmployee] = useState({
    name: "",
    email: "",
    address: "",
    dob: "",
    emergencyContact: "",
  });

  const [photo, setPhoto] = useState(null); // Estado para armazenar a foto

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
      name: "address",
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
      <Box 
        sx={{
          my: 4
        }}
      >
        <form onSubmit={handleSubmit}>
          <Grid
            container
            spacing={2}
            direction="column"
          >
            <TopicComponent
              topic={language.add_employee}
            />
            <FormImage
              photo={photo}
              setPhoto={setPhoto}
            />
            <FormFields
              employee={employee}
              setEmployee={setEmployee}
              fields={fields}
            />
            <AddButton
              text={language.add_employee}
            />
          </Grid>
        </form>
      </Box>
    </Container>
  );
};

export default EmployeeForm;
