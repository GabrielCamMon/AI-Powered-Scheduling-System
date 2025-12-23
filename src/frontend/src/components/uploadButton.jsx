import { IconButton, Tooltip, useMediaQuery } from '@mui/material';
import { useState } from 'react';
import { useConfig } from '@chainlit/react-client';

export function useUpload() {
    const [uploading, setUploading] = useState(false);
    const [error, setError] = useState(null);

    const uploadFile = async (file) => {
        setUploading(true);
        try {
            // Implement upload logic here
            // Example: await api.upload(file);
        } catch (err) {
            setError(err);
        } finally {
            setUploading(false);
        }
    };

    return { uploading, error, uploadFile };
}

const UploadButton = ({
    disabled,
    fileSpec,
    onFileUpload,
    onFileUploadError
}) => {
    const { config } = useConfig();
    const { uploadFile, uploading, error } = useUpload();

    const size = useMediaQuery((theme) => theme.breakpoints.down('sm'))
        ? 'small'
        : 'medium';

    if (!config?.features?.spontaneous_file_upload?.enabled) return null;

    const handleFileChange = async (event) => {
        const file = event.target.files[0];
        if (file) {
            try {
                await uploadFile(file);
                if (onFileUpload) onFileUpload(file);
            } catch (err) {
                if (onFileUploadError) onFileUploadError(err);
            }
        }
    };

    return (
        <Tooltip title={"Upload Files"}>
            <span>
                <input
                    id="upload-button-input"
                    type="file"
                    onChange={handleFileChange}
                    style={{ display: 'none' }}
                    disabled={disabled || uploading}
                />
                <label htmlFor="upload-button-input">
                    <IconButton
                        id={disabled || uploading ? 'upload-button-loading' : 'upload-button'}
                        disabled={disabled || uploading}
                        color="inherit"
                        size={size}
                        component="span"
                    >
                        {/* Replace with an actual icon, e.g., AttachmentIcon */}
                        <span role="img" aria-label="upload">📎</span>
                    </IconButton>
                </label>
            </span>
        </Tooltip>
    );
};

export default UploadButton;