import torch
from torch.utils.data import Dataset

class CSVDataset(Dataset):
    def __init__(self, data: list, label_col: int):
        self.data=torch.tensor(data,dtype=torch.float32)
        self.label_col=label_col
        self.features = torch.cat([self.data[:, :label_col],
                               self.data[:, label_col+1:]], dim=1)
        self.labels = self.data[:, label_col:label_col+1]

    def __len__(self) -> int:
        """
        Returns the number of rows.
        """
        return len(self.features)

    def __getitem__(self, idx: int) -> tuple[torch.Tensor, torch.Tensor]:
        """
        Returns (features, label) as float32 tensors of shapes (D,) and (1,).
        """
        return self.features[idx],self.labels[idx]
