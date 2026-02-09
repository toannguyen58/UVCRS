"""
Data models for KBB scraper.
"""
from .car_specs import CarModelData, BodyTypeData, Specification, TrimSpecification
from .db_schema import Vehicle, VehicleSpecs, VehicleFeatures, VehicleScores, FourTableDataset

__all__ = [
    "CarModelData",
    "BodyTypeData",
    "Specification",
    "TrimSpecification",
    "Vehicle",
    "VehicleSpecs",
    "VehicleFeatures",
    "VehicleScores",
    "FourTableDataset",
]
