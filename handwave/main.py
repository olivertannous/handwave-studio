import logging

from handwave.config import Config
from handwave.core.pipeline import HandWavePipeline


def main():
    logging.basicConfig(level=logging.INFO)

    # Simple CLI args could go here

    config = Config()
    # config.CAMERA_INDEX = "test_video.mp4" # Example

    pipeline = HandWavePipeline(config)

    try:
        pipeline.run()
    except KeyboardInterrupt:
        pipeline.cleanup()


if __name__ == "__main__":
    main()
