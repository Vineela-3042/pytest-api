from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
      
@pytest.fixture
def create_test_order():

    order_data = {
        "pet_id": 0,
    }
    pet_response = api_helpers.post_api_data("/store/order", order_data)
    assert pet_response.status_code == 201
    order = pet_response.json()
    validate(instance=order, schema=schemas.order)
    order_id = order['id']

    yield order_id


def test_patch_order_by_id(create_test_order):
    
    order_id = create_test_order
    update_data = {
        "status": "sold"    
    }
    test_endpoint = f"/store/order/{order_id}"
    response = api_helpers.patch_api_data(test_endpoint, update_data)
    assert response.status_code == 200
    response_message = response.json()
    assert_that(response_message['message'], contains_string("Order and pet status updated successfully"))

    pet_response = api_helpers.get_api_data("/pets/0")
    pet_data = pet_response.json()
    validate(instance=pet_data, schema=schemas.pet)
    assert_that(pet_data['status'], is_("sold"))


