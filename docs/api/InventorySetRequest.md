# InventorySetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**inventory** | **int** |  | 

## Example

```python
from linkyhub_api.models.inventory_set_request import InventorySetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of InventorySetRequest from a JSON string
inventory_set_request_instance = InventorySetRequest.from_json(json)
# print the JSON string representation of the object
print(InventorySetRequest.to_json())

# convert the object into a dict
inventory_set_request_dict = inventory_set_request_instance.to_dict()
# create an instance of InventorySetRequest from a dict
inventory_set_request_from_dict = InventorySetRequest.from_dict(inventory_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


