// src/components/PetriNetImage.tsx

import React from 'react';

interface Props {
  imagePath: string;
}

const PetriNetImage: React.FC<Props> = ({ imagePath }) => {
  if (!imagePath) {
    return <p className="text-gray-600">No Petri net image available.</p>;
  }

  const fullUrl = `http://localhost:8000/${imagePath.replace(/\\/g, '/')}`;

  return (
    <div className="my-6">
      <h3 className="text-lg font-semibold mb-2">🖼️ Petri Net</h3>
      <img
        src={fullUrl}
        alt="Petri Net"
        className="border rounded-lg shadow-md max-w-full h-auto"
      />
    </div>
  );
};

export default PetriNetImage;
